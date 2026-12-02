# gui.impl.lobby.clan_supply.main_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.clan_supply.main_view
- **Objects:** 252
- **Updated:** 2026-12-02 11:11:03

## Objects

### gui.impl.lobby.clan_supply.main_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/clan_supply/main_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "AccountSettings", 
    "ClanSupplyEventLogger", 
    "ClanSupplyLogKeys", 
    "ClanSupplyModel", 
    "ClanSupplyViews", 
    "Currency", 
    "GUI_SETTINGS", 
    "GUI_START_BEHAVIOR", 
    "GuiSettingsBehavior", 
    "IItemsCache", 
    "ISettingsCore", 
    "IWalletController", 
    "MainView", 
    "PresenterLazyLoader", 
    "ProgressionPage", 
    "QuestsPage", 
    "SETTINGS_SECTIONS", 
    "SubModelPresenter", 
    "TabModel", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_SubModelInfo", 
    "_logger", 
    "args2params", 
    "dependency", 
    "getMainSoundSpace", 
    "logging", 
    "partial", 
    "replaceNoneKwargsModel", 
    "showBrowserOverlayView", 
    "showStrongholds", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.AccountSettings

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

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.clan_supply.main_view.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.clan_supply.main_view.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Controls and Input, Resources and Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.clan_supply.main_view.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.clan_supply.main_view.ClanSupplyEventLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_eventParent", 
    "logCloseEvent", 
    "logOpenEvent"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### gui.impl.lobby.clan_supply.main_view.ClanSupplyEventLogger.logCloseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyEventLogger"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### gui.impl.lobby.clan_supply.main_view.ClanSupplyEventLogger.logOpenEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, parentScreen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyEventLogger"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### gui.impl.lobby.clan_supply.main_view.ClanSupplyLogKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BACK_BUTTON", 
    "CLAN_LANDING", 
    "HANGAR_HEADER", 
    "NOTIFICATION", 
    "PROGRESSION_SCREEN", 
    "QUESTS_SCREEN", 
    "SIDEBAR_PROGRESSION", 
    "SIDEBAR_QUEST", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ClanSupplyLogKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyLogKeys"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getCurrencyValue", 
    "getPageViewId", 
    "getProgressionModelType", 
    "getQuestsModelType", 
    "getSidebarType", 
    "onClose", 
    "onInfoPageOpen", 
    "progressionModel", 
    "questsModel", 
    "setCurrencyValue", 
    "setPageViewId", 
    "sidebar"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.getCurrencyValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.getPageViewId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.getProgressionModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.getQuestsModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.getSidebarType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.progressionModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.questsModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.setCurrencyValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.setPageViewId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.sidebar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ClanSupplyViews

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "PROGRESSION", 
    "QUESTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ClanSupplyViews._member_type_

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
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyViews"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.clan_supply.main_view.Currency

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

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.Currency"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.Currency"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.Currency"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.GUI_START_BEHAVIOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

GUI_START_BEHAVIOR

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.GuiSettingsBehavior

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BIRTHDAY_CALENDAR_INTRO_SHOWED", 
    "CLAN_SUPPLY_INTRO_SHOWN", 
    "COMP7_YEARLY_ANIMATION_SEEN", 
    "CREW_MENTORING_LICENSE_AWARDS_SHOWN", 
    "CREW_PE_WELCOME_SHOWN", 
    "DISPLAY_PLATOON_MEMBER_CLICKED", 
    "FREE_XP_INFO_DIALOG_SHOWED", 
    "IS_PRESTIGE_ONBOARDING_VIEWED", 
    "PRESTIGE_FIRST_ENTRY_NOTIFICATION_SHOWN", 
    "RANKED_WELCOME_VIEW_SHOWED", 
    "RANKED_WELCOME_VIEW_STARTED", 
    "VEH_POST_PROGRESSION_UNLOCK_MSG_NEED_SHOW", 
    "W2GT_APPLIED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.IItemsCache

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

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IItemsCache"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Vehicles

### gui.impl.lobby.clan_supply.main_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IItemsCache"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IItemsCache"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IItemsCache"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IItemsCache"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IItemsCache"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IItemsCache"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.IWalletController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IWalletController"
}

**Additional Topics:** Entities and Components

### gui.impl.lobby.clan_supply.main_view.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IWalletController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IWalletController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IWalletController"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IWalletController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.MainView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_MainView__clearPages", 
    "_MainView__currentPage", 
    "_MainView__initPages", 
    "_MainView__isClosingBySelf", 
    "_MainView__itemsCache", 
    "_MainView__onClose", 
    "_MainView__onInfoPageOpen", 
    "_MainView__onSideBarTabChanged", 
    "_MainView__openInfoPage", 
    "_MainView__presenterLoader", 
    "_MainView__settingsCore", 
    "_MainView__tabID2ScreenEventLog", 
    "_MainView__tabID2SidebarLog", 
    "_MainView__tabId", 
    "_MainView__tryShowInfoPage", 
    "_MainView__uiLogger", 
    "_MainView__updateBalance", 
    "_MainView__updateTabs", 
    "_MainView__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_initialize", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "switchPage", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.MainView._MainView__clearPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.MainView._MainView__currentPage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.MainView._MainView__initPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.MainView._MainView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.MainView._MainView__onInfoPageOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.MainView._MainView__onSideBarTabChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.MainView._MainView__openInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.MainView._MainView__tryShowInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.MainView._MainView__updateBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.MainView._MainView__updateTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.MainView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.MainView._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.clan_supply.main_view.MainView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.clan_supply.main_view.MainView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.MainView._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.MainView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.MainView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.MainView.switchPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.MainView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_PresenterLazyLoader__loadProgression", 
    "_PresenterLazyLoader__loadQuests", 
    "_PresenterLazyLoader__makeSubModel", 
    "_PresenterLazyLoader__tryToLoadPresenter", 
    "clear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Clans and Team Play, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader._PresenterLazyLoader__loadProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader"
}

**Additional Topics:** Clans and Team Play, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader._PresenterLazyLoader__loadQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader"
}

**Additional Topics:** Clans and Team Play, Crew and Skills, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader._PresenterLazyLoader__makeSubModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (viewAlias, loader)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader._PresenterLazyLoader__tryToLoadPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader"
}

**Additional Topics:** Clans and Team Play, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader"
}

**Additional Topics:** Clans and Team Play, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ProgressionPage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "_ProgressionPage__c11nService", 
    "_ProgressionPage__cachedProgressData", 
    "_ProgressionPage__cachedSettingsData", 
    "_ProgressionPage__checkProgressionIsCompleted", 
    "_ProgressionPage__fillStageModel", 
    "_ProgressionPage__fillVehicleModel", 
    "_ProgressionPage__findInitialSelectedStage", 
    "_ProgressionPage__findStyleRewardID", 
    "_ProgressionPage__findVehicleRewardIntCD", 
    "_ProgressionPage__isFindSelectedStageNeeded", 
    "_ProgressionPage__isMainRewardAvailable", 
    "_ProgressionPage__itemsCache", 
    "_ProgressionPage__onBuyStage", 
    "_ProgressionPage__onDataFailed", 
    "_ProgressionPage__onDataReceived", 
    "_ProgressionPage__onPreviewClick", 
    "_ProgressionPage__onRefresh", 
    "_ProgressionPage__onSelectStage", 
    "_ProgressionPage__onStageInfoRefresh", 
    "_ProgressionPage__rewardStyleID", 
    "_ProgressionPage__rewardVehicleIntCD", 
    "_ProgressionPage__selectedStageID", 
    "_ProgressionPage__tooltips", 
    "_ProgressionPage__updateBalance", 
    "_ProgressionPage__updateProgression", 
    "_ProgressionPage__updateStageInfo", 
    "_ProgressionPage__updateState", 
    "_ProgressionPage__validateRewards", 
    "_ProgressionPage__webController", 
    "_getCallbacks", 
    "_getEvents", 
    "createToolTip", 
    "getTooltipData", 
    "initialize", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__checkProgressionIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__fillStageModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (stageID, stageSettings, stageProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__fillVehicleModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleModel, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__findInitialSelectedStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__findStyleRewardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (pointSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Progression and Economy, Clans and Team Play, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__findVehicleRewardIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (pointSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Progression and Economy, Clans and Team Play, Equipment and Consumables, Vehicles

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__isMainRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (settingsData, progressData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Progression and Economy, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onBuyStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onDataFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onDataReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataName, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onPreviewClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onSelectStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onStageInfoRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__updateBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__updateProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsData, progressData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__updateStageInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__validateRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Progression and Economy, Clans and Team Play, Equipment and Consumables, Security and Validation

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ProgressionPage.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ProgressionPage.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ProgressionPage.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.ProgressionPage.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.QuestsPage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_QuestsPage__cachedQuestData", 
    "_QuestsPage__fillQuestModel", 
    "_QuestsPage__getConditionParams", 
    "_QuestsPage__getQuestSquadState", 
    "_QuestsPage__isPreviousRewardsEmpty", 
    "_QuestsPage__notificationCtrl", 
    "_QuestsPage__notifier", 
    "_QuestsPage__onClaimReward", 
    "_QuestsPage__onDataFailed", 
    "_QuestsPage__onDataReceived", 
    "_QuestsPage__onGoToClans", 
    "_QuestsPage__onRefresh", 
    "_QuestsPage__restartNotifier", 
    "_QuestsPage__tooltips", 
    "_QuestsPage__updateClanInfo", 
    "_QuestsPage__updateQuests", 
    "_QuestsPage__updateState", 
    "_QuestsPage__webController", 
    "_getCallbacks", 
    "_getEvents", 
    "createToolTip", 
    "finalize", 
    "getTooltipData", 
    "initialize", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__fillQuestModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questData, prevQuestData, screenStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__getConditionParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__getQuestSquadState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (conditionData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__isPreviousRewardsEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__onClaimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__onDataFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__onDataReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataName, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__onGoToClans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__onRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__restartNotifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeUntilUpdateState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__updateClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__updateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questsInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.main_view.QuestsPage._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.clan_supply.main_view.QuestsPage._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.clan_supply.main_view.QuestsPage.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.main_view.QuestsPage.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.main_view.QuestsPage.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.main_view.QuestsPage.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.main_view.QuestsPage.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.main_view.SETTINGS_SECTIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 77, 
  "attribute_names": [
    "ADVANCED_ACHIEVEMENTS_STORAGE", 
    "AIM_1", 
    "AIM_2", 
    "AIM_3", 
    "AIM_4", 
    "BATTLEPASS_CAROUSEL_FILTER_1", 
    "BATTLE_BORDER_MAP", 
    "BATTLE_COMM", 
    "BATTLE_EVENTS", 
    "BATTLE_HUD", 
    "BATTLE_MATTERS_QUESTS", 
    "BATTLE_PASS_STORAGE", 
    "CAROUSEL_FILTER_1", 
    "CAROUSEL_FILTER_2", 
    "CAROUSEL_FILTER_3", 
    "CAROUSEL_FILTER_3_GROUP", 
    "COMP7_CAROUSEL_FILTER_1", 
    "COMP7_CAROUSEL_FILTER_2", 
    "COMP7_CAROUSEL_FILTER_3", 
    "COMP7_LIGHT_CAROUSEL_FILTER_1", 
    "COMP7_LIGHT_CAROUSEL_FILTER_2", 
    "COMP7_LIGHT_CAROUSEL_FILTER_3", 
    "CONTACTS", 
    "CONTOUR", 
    "CONTROLS", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_LOG", 
    "DOG_TAGS", 
    "EPICBATTLE_CAROUSEL_FILTER_1", 
    "EPICBATTLE_CAROUSEL_FILTER_2", 
    "EPICBATTLE_CAROUSEL_FILTER_3", 
    "EULA_VERSION", 
    "FALLOUT", 
    "FEEDBACK", 
    "FUN_RANDOM_CAROUSEL_FILTER_1", 
    "FUN_RANDOM_CAROUSEL_FILTER_2", 
    "FUN_RANDOM_CAROUSEL_FILTER_3", 
    "GAME", 
    "GAMEPLAY", 
    "GAME_EXTENDED", 
    "GAME_EXTENDED_2", 
    "GRAPHICS", 
    "GUI_START_BEHAVIOR", 
    "HOLIDAY_OPS", 
    "LIMITED_UI_1", 
    "LIMITED_UI_2", 
    "LIMITED_UI_PERMANENT_1", 
    "LIMITED_UI_PERMANENT_2", 
    "MAPBOX_CAROUSEL_FILTER_1", 
    "MAPBOX_CAROUSEL_FILTER_2", 
    "MAPBOX_CAROUSEL_FILTER_3", 
    "MARKERS", 
    "MARKS_ON_GUN", 
    "ONCE_ONLY_HINTS", 
    "ONCE_ONLY_HINTS_2", 
    "ONCE_ONLY_HINTS_3", 
    "ONCE_ONLY_HINTS_GROUP", 
    "PERSONAL_MISSION_3", 
    "PERSONAL_MISSION_4", 
    "QUESTS_PROGRESS", 
    "RANKED_CAROUSEL_FILTER_1", 
    "RANKED_CAROUSEL_FILTER_2", 
    "RANKED_CAROUSEL_FILTER_3", 
    "REFERRAL_PROGRAM", 
    "ROYALE_CAROUSEL_FILTER_1", 
    "ROYALE_CAROUSEL_FILTER_2", 
    "SENIORITY_AWARDS_STORAGE", 
    "SESSION_STATS", 
    "SITUATIONAL_PERKS", 
    "SOUND", 
    "SPG_AIM", 
    "UI_STORAGE", 
    "UI_STORAGE_2", 
    "UI_STORAGE_GROUP", 
    "UNIT_FILTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.isLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.parentView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.TabModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getHasNotification", 
    "getId", 
    "setHasNotification", 
    "setId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.TabModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.TabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.TabModel.getHasNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.TabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.clan_supply.main_view.TabModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.TabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.TabModel.setHasNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.TabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.clan_supply.main_view.TabModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.TabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewFlags"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl"
}

### gui.impl.lobby.clan_supply.main_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl"
}

### gui.impl.lobby.clan_supply.main_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.clan_supply.main_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.clan_supply.main_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.clan_supply.main_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewSettings"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.clan_supply.main_view._SubModelInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_SubModelInfo(ID, presenter)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ID", 
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "presenter"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view._SubModelInfo.ID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view._SubModelInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view._SubModelInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view._SubModelInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view._SubModelInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _SubModelInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view._SubModelInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view._SubModelInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _SubModelInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.main_view._SubModelInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view._SubModelInfo.presenter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view._SubModelInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view._logger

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

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.clan_supply.main_view.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.getMainSoundSpace

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.partial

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

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.showBrowserOverlayView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.clan_supply.main_view.showStrongholds

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url=, reloadView=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

## Relationships

- gui.impl.lobby.clan_supply.main_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.SETTINGS_SECTIONS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyViews - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyViews - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ClanSupplyViews._member_type_ (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.questsModel (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.getQuestsModelType (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.setCurrencyValue (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.getCurrencyValue (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ClanSupplyModel._initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.setPageViewId (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.getSidebarType (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.getPageViewId (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.sidebar (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.progressionModel (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.getProgressionModelType (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.clan_supply.main_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.main_view.QuestsPage - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.QuestsPage - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.QuestsPage.viewModel (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__getQuestSquadState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.QuestsPage._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.QuestsPage.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__onClaimReward (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.QuestsPage._getEvents (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.QuestsPage.initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__onGoToClans (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__onDataReceived (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__updateClanInfo (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__restartNotifier (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.QuestsPage.finalize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__updateState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.QuestsPage.createToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__updateQuests (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__fillQuestModel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__getConditionParams (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__onDataFailed (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__onRefresh (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__isPreviousRewardsEmpty (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.MainView._MainView__onClose (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.MainView._MainView__updateTabs (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.MainView._finalize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.MainView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.MainView._MainView__tryShowInfoPage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.MainView.viewModel (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.MainView._MainView__clearPages (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.MainView._MainView__onInfoPageOpen (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.MainView._getEvents (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.MainView.switchPage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.MainView._MainView__initPages (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.MainView._onLoading (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.MainView._MainView__onSideBarTabChanged (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.MainView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.MainView._initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.MainView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.MainView._MainView__currentPage (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.MainView._MainView__openInfoPage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.MainView._MainView__updateBalance (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.TabModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.TabModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.TabModel.getHasNotification (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.TabModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.TabModel._initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.TabModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.TabModel.getId (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.TabModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.TabModel.setId (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.TabModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.TabModel.setHasNotification (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader._PresenterLazyLoader__loadQuests (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader._PresenterLazyLoader__tryToLoadPresenter (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader._PresenterLazyLoader__makeSubModel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader.clear (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader._PresenterLazyLoader__loadProgression (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.GuiSettingsBehavior - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.main_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage.viewModel (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__updateProgression (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onPreviewClick (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onRefresh (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onSelectStage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__validateRewards (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__updateStageInfo (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage._getEvents (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onDataReceived (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__findInitialSelectedStage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage.initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__findVehicleRewardIntCD (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onStageInfoRefresh (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__isMainRewardAvailable (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__fillVehicleModel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage.createToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__updateBalance (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__updateState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__fillStageModel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__findStyleRewardID (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__checkProgressionIsCompleted (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onBuyStage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onDataFailed (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyLogKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyLogKeys - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ClanSupplyLogKeys._member_type_ (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.main_view.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.Currency - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.Currency - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.Currency - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view._SubModelInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view._SubModelInfo - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view._SubModelInfo._replace (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view._SubModelInfo - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view._SubModelInfo._make (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view._SubModelInfo - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view._SubModelInfo.ID (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view._SubModelInfo - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view._SubModelInfo.presenter (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view._SubModelInfo - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view._SubModelInfo._asdict (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.impl.lobby.clan_supply.main_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyEventLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyEventLogger - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ClanSupplyEventLogger.logCloseEvent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyEventLogger - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.main_view.ClanSupplyEventLogger.logOpenEvent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.IWalletController.status (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.main_view.IWalletController.isSyncing (Runtime property descriptor)