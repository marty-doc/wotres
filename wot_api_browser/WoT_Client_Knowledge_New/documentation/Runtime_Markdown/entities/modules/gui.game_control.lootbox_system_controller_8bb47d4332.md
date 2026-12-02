# gui.game_control.lootbox_system_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.lootbox_system_controller
- **Objects:** 284
- **Updated:** 2026-12-02 11:05:23

## Objects

### gui.game_control.lootbox_system_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/lootbox_system_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "AccountSettings", 
    "AwardsManager", 
    "Currency", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "EventsHandler", 
    "IItemsCache", 
    "ILobbyContext", 
    "ILootBoxSystemController", 
    "LOOTBOX_SYSTEM", 
    "LOOTBOX_SYSTEM_CONFIG", 
    "LOOTBOX_TOKEN_PREFIX", 
    "LOOT_BOXES_HAS_NEW", 
    "LOOT_BOXES_INTRO_VIDEO_SHOWN", 
    "LOOT_BOXES_OPEN_ANIMATION_ENABLED", 
    "LOOT_BOXES_SELECTED_BOX", 
    "LOOT_BOXES_UNIQUE_ID", 
    "LOOT_BOXES_WAS_FINISHED", 
    "LOOT_BOXES_WAS_STARTED", 
    "LootBoxSystemController", 
    "LootBoxSystemEventConfig", 
    "Money", 
    "NotificationPriorityLevel", 
    "ResetLootBoxSystemStatisticsProcessor", 
    "SimpleNotifier", 
    "SoftException", 
    "SystemMessages", 
    "TYPE_CHECKING", 
    "_SettingsMgr", 
    "_logger", 
    "absolute_import", 
    "addCompensation", 
    "adisp_process", 
    "deepcopy", 
    "dependency", 
    "events", 
    "findFirst", 
    "first", 
    "g_eventBus", 
    "getLootboxStatisticsKey", 
    "getPurchaseGoldForCredits", 
    "getServerUTCTime", 
    "itervalues", 
    "listvalues", 
    "logging", 
    "parseAllOfSection", 
    "partial", 
    "registerViewsLoaders", 
    "unregisterViewsLoaders", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.AccountSettings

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.game_control.lootbox_system_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.game_control.lootbox_system_controller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Platform and System Integration

### gui.game_control.lootbox_system_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.AwardsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_AwardsManager__bonusesLayout", 
    "bonusesLayoutUpdate", 
    "composeBonuses", 
    "finalize", 
    "getIsVisible", 
    "getRarity", 
    "init", 
    "sortBonuses", 
    "sortMergeBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.AwardsManager.bonusesLayoutUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AwardsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.AwardsManager.composeBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AwardsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.AwardsManager.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AwardsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.AwardsManager.getIsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AwardsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.AwardsManager.getRarity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AwardsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.AwardsManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AwardsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.AwardsManager.sortBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AwardsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.AwardsManager.sortMergeBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.AwardsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Currency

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.game_control.lootbox_system_controller.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.game_control.lootbox_system_controller.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.game_control.lootbox_system_controller.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.EventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.game_control.lootbox_system_controller.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.game_control.lootbox_system_controller.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.game_control.lootbox_system_controller.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.game_control.lootbox_system_controller.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.lootbox_system_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### gui.game_control.lootbox_system_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.lootbox_system_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.lootbox_system_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.lootbox_system_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.lootbox_system_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.lootbox_system_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.lootbox_system_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.lootbox_system_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.lootbox_system_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.lootbox_system_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.lootbox_system_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.eventNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.getActiveBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.getActiveEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.getActiveTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.getBoxInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.getBoxInfoByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.getBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.getBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.getBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.getBoxesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.getBoxesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.getBoxesPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.getPendingRerollRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.isEnoughMoneyForReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.isLootBoxesAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.mainEntryPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.resetStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.ILootBoxSystemController.useStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LOOTBOX_SYSTEM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBoxSystem

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LOOTBOX_SYSTEM_CONFIG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootbox_system_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.LOOTBOX_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBox:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LOOT_BOXES_HAS_NEW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBoxesHasNew

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LOOT_BOXES_INTRO_VIDEO_SHOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBoxesIntroVideoShown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LOOT_BOXES_OPEN_ANIMATION_ENABLED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBoxesOpenAnimationEnabled

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LOOT_BOXES_SELECTED_BOX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBoxesSelectedBox

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LOOT_BOXES_UNIQUE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBoxesUniqueID

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LOOT_BOXES_WAS_FINISHED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBoxesWasFinished

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LOOT_BOXES_WAS_STARTED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBoxesWasStarted

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "_LootBoxSystemController__fillBoxData", 
    "_LootBoxSystemController__getBoxesCount", 
    "_LootBoxSystemController__getConfig", 
    "_LootBoxSystemController__getEventConfig", 
    "_LootBoxSystemController__getTimeToStatusChange", 
    "_LootBoxSystemController__getTooltipConfig", 
    "_LootBoxSystemController__itemsCache", 
    "_LootBoxSystemController__lobbyContext", 
    "_LootBoxSystemController__onBoxesUpdate", 
    "_LootBoxSystemController__onNotifyStatusChange", 
    "_LootBoxSystemController__onServerSettingsChanged", 
    "_LootBoxSystemController__onTokensUpdated", 
    "_LootBoxSystemController__start", 
    "_LootBoxSystemController__startNotifiers", 
    "_LootBoxSystemController__stop", 
    "_LootBoxSystemController__updateAwardsManager", 
    "_LootBoxSystemController__updateBoxes", 
    "_LootBoxSystemController__updateBoxesCount", 
    "_LootBoxSystemController__updateBoxesCountAndNotify", 
    "_LootBoxSystemController__updateBoxesInfo", 
    "_getCallbacks", 
    "_getEvents", 
    "eventNames", 
    "fini", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.ILootBoxSystemController", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__fillBoxData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBox, bonusesData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__getBoxesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__getEventConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__getTimeToStatusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__getTooltipConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__onBoxesUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__onNotifyStatusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__onTokensUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__startNotifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__updateAwardsManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__updateBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__updateBoxesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__updateBoxesCountAndNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__updateBoxesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.lootbox_system_controller.LootBoxSystemController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.eventNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.getActiveBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.getActiveEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.getActiveTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.getBoxInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.getBoxInfoByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.getBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.getBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.getBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.getBoxesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.getBoxesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.getBoxesPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.getPendingRerollRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.game_control.lootbox_system_controller.LootBoxSystemController.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.isEnoughMoneyForReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.isLootBoxesAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.mainEntryPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.resetStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemController.useStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemEventConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getActiveTime"
  ], 
  "bases": [
    "helpers.server_settings._LootBoxSystemEventConfig"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.LootBoxSystemEventConfig.getActiveTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.LootBoxSystemEventConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.game_control.lootbox_system_controller.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.game_control.lootbox_system_controller.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.game_control.lootbox_system_controller.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.NotificationPriorityLevel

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Social Features and Communication

### gui.game_control.lootbox_system_controller.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.NotificationPriorityLevel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Social Features and Communication

### gui.game_control.lootbox_system_controller.ResetLootBoxSystemStatisticsProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ResetLootBoxSystemStatisticsProcessor__dialogConfirmator", 
    "_ResetLootBoxSystemStatisticsProcessor__showResetStatsDialog", 
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Statistics and Analytics, Platform and System Integration, Equipment and Consumables, User Interface

### gui.game_control.lootbox_system_controller.ResetLootBoxSystemStatisticsProcessor._ResetLootBoxSystemStatisticsProcessor__dialogConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ResetLootBoxSystemStatisticsProcessor"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Equipment and Consumables

### gui.game_control.lootbox_system_controller.ResetLootBoxSystemStatisticsProcessor._ResetLootBoxSystemStatisticsProcessor__showResetStatsDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ResetLootBoxSystemStatisticsProcessor"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Equipment and Consumables

### gui.game_control.lootbox_system_controller.ResetLootBoxSystemStatisticsProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ResetLootBoxSystemStatisticsProcessor"
}

**Additional Topics:** Statistics and Analytics, Platform and System Integration, Equipment and Consumables, Events and Handlers

### gui.game_control.lootbox_system_controller.ResetLootBoxSystemStatisticsProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.ResetLootBoxSystemStatisticsProcessor"
}

**Additional Topics:** Statistics and Analytics, Platform and System Integration, Client-Server Communication, Equipment and Consumables

### gui.game_control.lootbox_system_controller.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller.SimpleNotifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Social Features and Communication

### gui.game_control.lootbox_system_controller.SoftException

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Platform and System Integration

### gui.game_control.lootbox_system_controller.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller._SettingsMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SettingsMgr__DEFAULTS", 
    "_SettingsMgr__generateUniqueID", 
    "_SettingsMgr__lootBoxes", 
    "get", 
    "set", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller._SettingsMgr._SettingsMgr__generateUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller._SettingsMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller._SettingsMgr.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller._SettingsMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller._SettingsMgr.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller._SettingsMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller._SettingsMgr.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.lootbox_system_controller._SettingsMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Platform and System Integration

### gui.game_control.lootbox_system_controller.addCompensation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, User Interface

### gui.game_control.lootbox_system_controller.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.getLootboxStatisticsKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.getPurchaseGoldForCredits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.game_control.lootbox_system_controller.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.parseAllOfSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.lootbox_system_controller.partial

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.lootbox_system_controller.registerViewsLoaders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.game_control.lootbox_system_controller.unregisterViewsLoaders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.game_control.lootbox_system_controller.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.game_control.lootbox_system_controller.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

## Relationships

- gui.game_control.lootbox_system_controller.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.lootbox_system_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.EventsHandler._getListeners (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.EventsHandler._subscribe (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.EventsHandler._getEvents (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.lootbox_system_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.lootbox_system_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.lootbox_system_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.lootbox_system_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.lootbox_system_controller - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.game_control.lootbox_system_controller.ResetLootBoxSystemStatisticsProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.game_control.lootbox_system_controller.ResetLootBoxSystemStatisticsProcessor - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ResetLootBoxSystemStatisticsProcessor._request (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ResetLootBoxSystemStatisticsProcessor - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ResetLootBoxSystemStatisticsProcessor._errorHandler (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ResetLootBoxSystemStatisticsProcessor - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ResetLootBoxSystemStatisticsProcessor._ResetLootBoxSystemStatisticsProcessor__showResetStatsDialog (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ResetLootBoxSystemStatisticsProcessor - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ResetLootBoxSystemStatisticsProcessor._ResetLootBoxSystemStatisticsProcessor__dialogConfirmator (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.lootbox_system_controller.Currency - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Currency.currencyExternalName (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Currency - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Currency.currencyInternalName (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Currency - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Currency.convertExternal (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AwardsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.lootbox_system_controller.AwardsManager - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AwardsManager.finalize (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AwardsManager - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AwardsManager.getRarity (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AwardsManager - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AwardsManager.bonusesLayoutUpdate (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AwardsManager - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AwardsManager.init (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AwardsManager - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AwardsManager.sortMergeBonuses (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AwardsManager - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AwardsManager.sortBonuses (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AwardsManager - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AwardsManager.getIsVisible (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AwardsManager - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AwardsManager.composeBonuses (Runtime class dictionary)
- gui.game_control.lootbox_system_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.lootbox_system_controller.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.lootbox_system_controller.NotificationPriorityLevel - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.lootbox_system_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.lootbox_system_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.lootbox_system_controller._SettingsMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.lootbox_system_controller._SettingsMgr - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller._SettingsMgr.set (Runtime class dictionary)
- gui.game_control.lootbox_system_controller._SettingsMgr - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller._SettingsMgr.get (Runtime class dictionary)
- gui.game_control.lootbox_system_controller._SettingsMgr - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller._SettingsMgr._SettingsMgr__generateUniqueID (Runtime class dictionary)
- gui.game_control.lootbox_system_controller._SettingsMgr - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller._SettingsMgr.update (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.ILootBoxSystemController (Runtime class __bases__)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.useStats (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__start (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.onDisconnected (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__updateBoxes (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__onNotifyStatusChange (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.fini (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_PROPERTY** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.eventNames (Runtime property descriptor)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_PROPERTY** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__stop (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__getBoxesCount (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__getEventConfig (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__updateBoxesCount (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController._getCallbacks (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__getConfig (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.getSetting (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__updateBoxesCountAndNotify (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__getTimeToStatusChange (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__updateBoxesInfo (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__onTokensUpdated (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__onBoxesUpdate (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__fillBoxData (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController._getEvents (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.onLobbyInited (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.isActive (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_PROPERTY** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.setSetting (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.getBox (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__getTooltipConfig (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__startNotifiers (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController._LootBoxSystemController__updateAwardsManager (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.lootbox_system_controller.SimpleNotifier - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.LootBoxSystemEventConfig - **INHERITS** -> helpers.server_settings._LootBoxSystemEventConfig (Runtime class __bases__)
- gui.game_control.lootbox_system_controller.LootBoxSystemEventConfig - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.LootBoxSystemEventConfig.getActiveTime (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.ILootBoxSystemController - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.game_control.lootbox_system_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.lootbox_system_controller - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.game_control.lootbox_system_controller - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.game_control.lootbox_system_controller.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_PROPERTY** -> gui.game_control.lootbox_system_controller.Money.gold (Runtime property descriptor)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.getShortage (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.replace (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money._setValue (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.apply (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_PROPERTY** -> gui.game_control.lootbox_system_controller.Money.eventCoin (Runtime property descriptor)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_PROPERTY** -> gui.game_control.lootbox_system_controller.Money.equipCoin (Runtime property descriptor)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.iterallitems (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.getNegative (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.toMoneyTuple (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.hasMoney (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.get (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_PROPERTY** -> gui.game_control.lootbox_system_controller.Money.bpcoin (Runtime property descriptor)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.replaceAll (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.iteritems (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.copy (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_PROPERTY** -> gui.game_control.lootbox_system_controller.Money.crystal (Runtime property descriptor)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.getPositive (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.toAbs (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.getCurrency (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.isDefined (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.makeMoney (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.isCompound (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.extractMoneyDict (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money._Money__convert (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.isSet (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_PROPERTY** -> gui.game_control.lootbox_system_controller.Money.currencies (Runtime property descriptor)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.exchange (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.makeFrom (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.isCurrencyDefined (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money._copy (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.toNonNegative (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.toDictsList (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.toSignDict (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.getSetCurrencies (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_PROPERTY** -> gui.game_control.lootbox_system_controller.Money.credits (Runtime property descriptor)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.items (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.toDict (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.Money - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.Money.getSignValue (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.lootbox_system_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.lootbox_system_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.lootbox_system_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.lootbox_system_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.lootbox_system_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.lootbox_system_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.lootbox_system_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.lootbox_system_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.lootbox_system_controller.IItemsCache.onDisconnected (Runtime class dictionary)