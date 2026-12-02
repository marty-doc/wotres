# gui.impl.lobby.tech_tree.tech_tree_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.tech_tree.tech_tree_view
- **Objects:** 328
- **Updated:** 2026-12-02 11:13:39

## Objects

### gui.impl.lobby.tech_tree.tech_tree_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tech_tree/tech_tree_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "AccountSettings", 
    "BackportContextMenuWindow", 
    "BackportTooltipWindow", 
    "BaseStateObserver", 
    "Event", 
    "GUINode", 
    "ILobbyContext", 
    "IRoutableView", 
    "IVehicleComparisonBasket", 
    "LobbySubViewEnv", 
    "NATIONS_VISITED", 
    "NODE_STATE", 
    "NODE_STATE_FLAGS", 
    "NationEnum", 
    "NationTreeData", 
    "R", 
    "SelectedNation", 
    "SubstateRouter", 
    "TECHTREE_SOUND_SPACE", 
    "TOOLTIPS_CONSTANTS", 
    "TTListenerDecorator", 
    "TechTreeView", 
    "TechTreeViewModel", 
    "TechTreeWindow", 
    "TechtreeState", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "_NationTreeViewDumper", 
    "_TechTreeStatesObserver", 
    "_VEHICLE_URL_FILTER_PARAM", 
    "_getVehCDs", 
    "_logger", 
    "args2params", 
    "createContextMenuData", 
    "createTooltipData", 
    "dependency", 
    "dumpers", 
    "fillStringsArray", 
    "first", 
    "g_techTreeDP", 
    "getLobbyStateMachine", 
    "getLogger", 
    "getPremiumVehiclesUrl", 
    "hasCollectibleVehicles", 
    "json", 
    "nations", 
    "shared_events", 
    "showVehicleHubModules", 
    "typing", 
    "visitor"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Security and Validation

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BackportContextMenuWindow__appLoader", 
    "_BackportContextMenuWindow__contextMenuData", 
    "_BackportContextMenuWindow__contextMenuHideHandler", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow"
}

### gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow"
}

### gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow"
}

### gui.impl.lobby.tech_tree.tech_tree_view.BackportTooltipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.tech_tree.tech_tree_view.GUINode

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GUINode(id, state, unlockProps)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "id", 
    "state", 
    "unlockProps"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.GUINode._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.GUINode"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.GUINode._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GUINode object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.GUINode"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.GUINode._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GUINode object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.GUINode"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.GUINode.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.GUINode"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.GUINode.state

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.GUINode"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.GUINode.unlockProps

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.GUINode"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.IRoutableView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRouterModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.IRoutableView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IRoutableView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.addVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.addVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.applyNewParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.cloneVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.getVehicleAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.getVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.isFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.isReadyToAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.maxVehiclesToCompare

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.removeAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.removeVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.revertVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.LobbySubViewEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.NATIONS_VISITED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

nationsVisited

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "add", 
    "addIfNot", 
    "canTradeIn", 
    "canTradeOff", 
    "change2Unlocked", 
    "changeLast2Buy", 
    "hasBlueprints", 
    "inInventory", 
    "isActionVehicle", 
    "isAnnouncement", 
    "isAvailable2Buy", 
    "isAvailable2Sell", 
    "isAvailable2Unlock", 
    "isBuyForCredits", 
    "isBuyForGold", 
    "isCollectible", 
    "isCollectibleActionVehicle", 
    "isInstalled", 
    "isNext2Unlock", 
    "isPremium", 
    "isRentAvailable", 
    "isRentalOver", 
    "isRestoreAvailable", 
    "isUnlocked", 
    "isVehicleCanBeChanged", 
    "isWasInBattle", 
    "printStates", 
    "remove", 
    "removeIfHas", 
    "setNext2Unlock"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.addIfNot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.canTradeIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.canTradeOff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.change2Unlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.changeLast2Buy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, isLast2Buy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.hasBlueprints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.inInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isActionVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, Vehicles, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isAnnouncement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isAvailable2Buy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isAvailable2Sell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isAvailable2Unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isBuyForCredits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isBuyForGold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isCollectible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isCollectibleActionVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, Vehicles, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isNext2Unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isRentAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isRentalOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isVehicleCanBeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, Vehicles, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isWasInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.printStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.removeIfHas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.setNext2Unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE_FLAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "ACTION", 
    "ANNOUNCEMENT", 
    "AUTO_UNLOCKED", 
    "BLUEPRINT", 
    "CAN_SELL", 
    "CAN_TRADE_IN", 
    "CAN_TRADE_OFF", 
    "COLLECTIBLE", 
    "COLLECTIBLE_ACTION", 
    "DASHED", 
    "ELITE", 
    "ENOUGH_MONEY", 
    "ENOUGH_XP", 
    "HAS_TECH_TREE_EVENT", 
    "INSTALLED", 
    "IN_INVENTORY", 
    "LAST_2_BUY", 
    "LOCKED", 
    "NEXT_2_UNLOCK", 
    "NOT_CLICKABLE", 
    "PREMIUM", 
    "PURCHASE_DISABLED", 
    "RENT_AVAILABLE", 
    "RESTORE_AVAILABLE", 
    "SELECTED", 
    "TECH_TREE_EVENT_DISCOUNT_ONLY", 
    "UNLOCKED", 
    "VEHICLE_CAN_BE_CHANGED", 
    "VEHICLE_IN_RENT", 
    "VEHICLE_RENTAL_IS_OVER", 
    "WAS_IN_BATTLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NationEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "CHINA", 
    "CZECHOSLOVAKIA", 
    "FRANCE", 
    "GERMANY", 
    "ITALY", 
    "JAPAN", 
    "POLAND", 
    "SWEDEN", 
    "UK", 
    "USA", 
    "USSR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.NationEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationEnum"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_NationTreeData__isInInventory", 
    "_canSell", 
    "_change2Unlocked", 
    "_change2UnlockedByCD", 
    "_changeNext2Unlock", 
    "_changePreviouslyUnlockedByCD", 
    "_findActionNode", 
    "_findSelectedNode", 
    "_makeAnnouncementNode", 
    "_makeRealExposedNode", 
    "_needLast2BuyFlag", 
    "clear", 
    "getRootItem", 
    "invalidateUnlocks", 
    "invalidateXpCosts", 
    "load"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._NationTreeData__isInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._canSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._change2Unlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._change2UnlockedByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._changeNext2Unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD, unlockProps, unlockStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._changePreviouslyUnlockedByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._findActionNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._findSelectedNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._makeAnnouncementNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (node, displayInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._makeRealExposedNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, node, guiItem, unlockStats, displayInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._needLast2BuyFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData.getRootItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData.invalidateUnlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlocks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData.invalidateXpCosts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData.load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_SelectedNation__index", 
    "byDefault", 
    "clear", 
    "getIndex", 
    "getName", 
    "select"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation.byDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation.select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "fini", 
    "init", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TECHTREE_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TOOLTIPS_CONSTANTS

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TTListenerDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_blueprints", 
    "_items", 
    "_prbListener", 
    "_rent", 
    "_restore", 
    "_stats", 
    "_wallet", 
    "startListen", 
    "stopListen"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.listeners._Listener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Python API and Object Model

### gui.impl.lobby.tech_tree.tech_tree_view.TTListenerDecorator.startListen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, page)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TTListenerDecorator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Python API and Object Model

### gui.impl.lobby.tech_tree.tech_tree_view.TTListenerDecorator.stopListen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TTListenerDecorator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Python API and Object Model

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_TechTreeView__cmpBasket", 
    "_TechTreeView__fillNodeOverrides", 
    "_TechTreeView__fillTechTreeNodes", 
    "_TechTreeView__fullUpdateOfViewModel", 
    "_TechTreeView__getCollectableVehiclesSate", 
    "_TechTreeView__invalidateAllCurrencies", 
    "_TechTreeView__lobbyContext", 
    "_TechTreeView__onAddToCompare", 
    "_TechTreeView__onInitNation", 
    "_TechTreeView__onOpenAboutVehicle", 
    "_TechTreeView__onOpenCollectableVehicles", 
    "_TechTreeView__onOpenPremiumShop", 
    "_TechTreeView__onSwitchNation", 
    "_TechTreeView__updateAllNodeOverrides", 
    "_TechTreeView__updateCollectableVehiclesState", 
    "_TechTreeView__updateNodeOverrides", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoaded", 
    "_onLoading", 
    "clearSelectedNation", 
    "createContextMenu", 
    "createToolTip", 
    "getRouterModel", 
    "invalidateBlueprintMode", 
    "invalidateBlueprints", 
    "invalidateCredits", 
    "invalidateDiscounts", 
    "invalidateElites", 
    "invalidateFreeXP", 
    "invalidateGold", 
    "invalidateInventory", 
    "invalidatePrbState", 
    "invalidateRent", 
    "invalidateRestore", 
    "invalidateUnlocks", 
    "invalidateVTypeXP", 
    "invalidateVehCompare", 
    "invalidateVehLocks", 
    "invalidateVehPostProgression", 
    "invalidateVehicleCollectorState", 
    "invalidateWalletStatus", 
    "redraw", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__fillNodeOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm, nodeOverridesDump)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__fillTechTreeNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm, techTreeNodesDump)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__fullUpdateOfViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__getCollectableVehiclesSate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__invalidateAllCurrencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onAddToCompare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onInitNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onOpenAboutVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onOpenCollectableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onOpenPremiumShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onSwitchNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__updateAllNodeOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__updateCollectableVehiclesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__updateNodeOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodesToUpdate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.clearSelectedNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateBlueprintMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Security and Validation

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateBlueprints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blueprints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateCredits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Security and Validation

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateElites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elites)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateFreeXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateGold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidatePrbState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Store and Purchases

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateUnlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlocks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateVTypeXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateVehCompare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateVehLocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, locks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Security and Validation

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateVehicleCollectorState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateWalletStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.redraw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_initialize", 
    "getAvailableNations", 
    "getAvailableNationsType", 
    "getCollectableVehiclesAvailable", 
    "getFirstHighlightedLevel", 
    "getNodeOverrides", 
    "getNodeOverridesType", 
    "getRouterType", 
    "getSelectedNation", 
    "getShowWelcomeAnimation", 
    "getTechTreeNodes", 
    "getTechTreeNodesType", 
    "onAddToCompare", 
    "onOpenAboutVehicle", 
    "onOpenCollectableVehicles", 
    "onOpenPremiumShop", 
    "router", 
    "setAvailableNations", 
    "setCollectableVehiclesAvailable", 
    "setFirstHighlightedLevel", 
    "setNodeOverrides", 
    "setSelectedNation", 
    "setShowWelcomeAnimation", 
    "setTechTreeNodes"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getAvailableNations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getAvailableNationsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getCollectableVehiclesAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getFirstHighlightedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getNodeOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getNodeOverridesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getRouterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getSelectedNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getShowWelcomeAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getTechTreeNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getTechTreeNodesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.router

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setAvailableNations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setCollectableVehiclesAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setFirstHighlightedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setNodeOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setSelectedNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setShowWelcomeAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setTechTreeNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.TechTreeWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "_targetsTechtreeState", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState._targetsTechtreeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl"
}

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl"
}

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl"
}

### gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl"
}

### gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl"
}

### gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl"
}

### gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl"
}

### gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl"
}

### gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl"
}

### gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl"
}

### gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl"
}

### gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getNodeOverrides", 
    "_getTechTreeNodes", 
    "clear", 
    "dump"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.dumpers._BaseDumper"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper._getNodeOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper._getTechTreeNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, node, nodeRows)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper.dump

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.tech_tree.tech_tree_view._VEHICLE_URL_FILTER_PARAM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view._getVehCDs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (invalidationResult)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.tech_tree.tech_tree_view.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.createContextMenuData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tech_tree.tech_tree_view.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.fillStringsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (strings, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tech_tree.tech_tree_view.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.tech_tree.tech_tree_view.getPremiumVehiclesUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.hasCollectibleVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tech_tree.tech_tree_view.showVehicleHubModules

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.tech_tree.tech_tree_view.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE_FLAGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver.onExitState (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver.isObservingState (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver.clear (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.BaseStateObserver.onEnterState (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData - **INHERITS** -> gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData.load (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._NationTreeData__isInInventory (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData.invalidateUnlocks (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._makeAnnouncementNode (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._canSell (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._changeNext2Unlock (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._needLast2BuyFlag (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._findSelectedNode (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._findActionNode (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._makeRealExposedNode (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._change2Unlocked (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData.clear (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._change2UnlockedByCD (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData.invalidateXpCosts (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData.getRootItem (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NationTreeData._changePreviouslyUnlockedByCD (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.LobbySubViewEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.impl.lobby.tech_tree.tech_tree_view.GUINode - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.GUINode - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.GUINode._make (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.GUINode - **DECLARES_PROPERTY** -> gui.impl.lobby.tech_tree.tech_tree_view.GUINode.id (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.GUINode - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.GUINode._replace (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.GUINode - **DECLARES_PROPERTY** -> gui.impl.lobby.tech_tree.tech_tree_view.GUINode.state (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.GUINode - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.GUINode._asdict (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.GUINode - **DECLARES_PROPERTY** -> gui.impl.lobby.tech_tree.tech_tree_view.GUINode.unlockProps (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation.getIndex (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation.clear (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation.byDefault (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation.getName (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.SelectedNation.select (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.tech_tree.tech_tree_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.tech_tree.tech_tree_view - **IMPORTS** -> json (Runtime module namespace reference)
- gui.impl.lobby.tech_tree.tech_tree_view - **IMPORTS** -> frameworks_common.state_machine.visitor (Runtime module namespace reference)
- gui.impl.lobby.tech_tree.tech_tree_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tech_tree.tech_tree_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getRouterType (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getTechTreeNodesType (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setCollectableVehiclesAvailable (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getTechTreeNodes (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getCollectableVehiclesAvailable (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getAvailableNationsType (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setNodeOverrides (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setFirstHighlightedLevel (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getNodeOverrides (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setTechTreeNodes (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setSelectedNation (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getShowWelcomeAnimation (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getSelectedNation (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setAvailableNations (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getNodeOverridesType (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getAvailableNations (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.router (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.setShowWelcomeAnimation (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeViewModel.getFirstHighlightedLevel (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter.fini (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter.onEnterState (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter.isObservingState (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.SubstateRouter.init (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.IRoutableView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.IRoutableView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.IRoutableView.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TTListenerDecorator - **INHERITS** -> gui.Scaleform.daapi.view.lobby.techtree.listeners._Listener (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.TTListenerDecorator - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TTListenerDecorator.startListen (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TTListenerDecorator - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TTListenerDecorator.stopListen (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **INHERITS** -> gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateVehicleCollectorState (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_PROPERTY** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.viewModel (Runtime property descriptor)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.clearSelectedNation (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onSwitchNation (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateDiscounts (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateFreeXP (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidatePrbState (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateWalletStatus (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__updateCollectableVehiclesState (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onOpenPremiumShop (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateCredits (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateBlueprints (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__fullUpdateOfViewModel (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onOpenCollectableVehicles (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateRent (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateVehPostProgression (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onInitNation (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__fillTechTreeNodes (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateUnlocks (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._finalize (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateVehCompare (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onAddToCompare (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__getCollectableVehiclesSate (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateInventory (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._getEvents (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateGold (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__fillNodeOverrides (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateVTypeXP (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.redraw (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateBlueprintMode (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateVehLocks (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__updateAllNodeOverrides (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__updateNodeOverrides (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__onOpenAboutVehicle (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateRestore (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView.invalidateElites (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechTreeView._TechTreeView__invalidateAllCurrencies (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState.registerStates (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState._targetsTechtreeState (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.TechtreeState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.techtree.dumpers (Runtime module namespace reference)
- gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver.isObservingState (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver.clear (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view._TechTreeStatesObserver.onEnterState (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.BackportContextMenuWindow._initialize (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.tech_tree.tech_tree_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper - **INHERITS** -> gui.Scaleform.daapi.view.lobby.techtree.dumpers._BaseDumper (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper._getTechTreeNodes (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper.dump (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper.clear (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view._NationTreeViewDumper._getNodeOverrides (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.inInventory (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isActionVehicle (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isNext2Unlock (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isRentAvailable (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isBuyForGold (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isPremium (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.canTradeIn (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.removeIfHas (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.addIfNot (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.setNext2Unlock (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isCollectible (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.printStates (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isAvailable2Sell (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.change2Unlocked (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isWasInBattle (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isBuyForCredits (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isAvailable2Unlock (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.canTradeOff (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.add (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.remove (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.hasBlueprints (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isRestoreAvailable (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isVehicleCanBeChanged (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isAvailable2Buy (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isInstalled (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isCollectibleActionVehicle (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isRentalOver (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.changeLast2Buy (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isAnnouncement (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NODE_STATE.isUnlocked (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view.NationEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tech_tree.tech_tree_view.NationEnum - **DECLARES_METHOD** -> gui.impl.lobby.tech_tree.tech_tree_view.NationEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.tech_tree.tech_tree_view - **IMPORTS** -> Event (Runtime module namespace reference)