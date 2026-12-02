# gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers
- **Objects:** 218
- **Updated:** 2026-12-02 11:02:23

## Objects

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_cm_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "AccountSettings", 
    "IHangarSpace", 
    "IItemsCache", 
    "ILobbyContext", 
    "IVehicleComparisonBasket", 
    "ItemsActionsFactory", 
    "MENU", 
    "NATION_CHANGE_VIEWED", 
    "PostProgressionContextMenuHandler", 
    "SimpleVehicleCMHandler", 
    "VEHICLE", 
    "absolute_import", 
    "canBuyGoldForVehicleThroughWeb", 
    "dependency", 
    "isAvailableForPurchase", 
    "shared_events", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

**Additional Topics:** Entities and Components

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

**Additional Topics:** Entities and Components

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

**Additional Topics:** Camera and View

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket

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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.addVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.addVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.applyNewParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.cloneVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.getVehicleAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.getVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.isFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.isReadyToAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.maxVehiclesToCompare

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.removeAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.removeVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.revertVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER_BONUS_BOOSTER_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_FL_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_XP", 
    "BOOSTER_BONUS_ENUM", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_ENUM", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_REPAIR", 
    "BOOSTER_DESCRIPTION_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_EFFECTTIME", 
    "BOOSTER_DESCRIPTION_EFFECTVALUETIME", 
    "BOOSTER_DESCRIPTION_ENUM", 
    "BOOSTER_INFLUENCE_BOOSTER_CREDITS", 
    "BOOSTER_INFLUENCE_BOOSTER_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FL_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_XP", 
    "BOOSTER_INFLUENCE_ENUM", 
    "BOOSTER_LABEL_BOOSTER_CREDITS", 
    "BOOSTER_LABEL_BOOSTER_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_XP", 
    "BOOSTER_LIMIT_BOOSTER_FL_XP", 
    "BOOSTER_LIMIT_ENUM", 
    "BOOSTER_QUALITY_BIG", 
    "BOOSTER_QUALITY_ENUM", 
    "BOOSTER_QUALITY_MEDIUM", 
    "BOOSTER_QUALITY_SMALL", 
    "BOOSTER_USERNAME_BOOSTER_CREDITS", 
    "BOOSTER_USERNAME_BOOSTER_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_FL_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_REPAIR", 
    "BOOSTER_USERNAME_BOOSTER_XP", 
    "BOOSTER_USERNAME_ENUM", 
    "BROWSER_CUSTOMTITLE_ENUM", 
    "BROWSER_CUSTOMTITLE_FORT_CONGRATULATION", 
    "BROWSER_CUSTOMTITLE_FORT_OFFENSIVERESULT", 
    "BROWSER_DATAUNAVAILABLE_DESCRIPTION", 
    "BROWSER_DATAUNAVAILABLE_HEADER", 
    "BROWSER_WINDOW_TITLE", 
    "CAROUSELFILTER_IGR", 
    "CAROUSEL_TANK_FILTER_ALL", 
    "CAROUSEL_TANK_FILTER_ASSAULT", 
    "CAROUSEL_TANK_FILTER_AT_SPG", 
    "CAROUSEL_TANK_FILTER_BREAK", 
    "CAROUSEL_TANK_FILTER_CANINSTALLATTACHMENTS", 
    "CAROUSEL_TANK_FILTER_HEAVYTANK", 
    "CAROUSEL_TANK_FILTER_LIGHTTANK", 
    "CAROUSEL_TANK_FILTER_MEDIUMTANK", 
    "CAROUSEL_TANK_FILTER_OWN3DSTYLE", 
    "CAROUSEL_TANK_FILTER_READY", 
    "CAROUSEL_TANK_FILTER_SCOUT", 
    "CAROUSEL_TANK_FILTER_SNIPER", 
    "CAROUSEL_TANK_FILTER_SPG", 
    "CAROUSEL_TANK_FILTER_SUPPORT", 
    "CAROUSEL_TANK_FILTER_UNIVERSAL", 
    "CENTERISAVAILABLE", 
    "CENTERISUNAVAILABLE", 
    "CLASSES_ANYTYPE", 
    "CLASSES_AT_SPG", 
    "CLASSES_HEAVYTANK", 
    "CLASSES_LIGHTTANK", 
    "CLASSES_MEDIUMTANK", 
    "CLASSES_SHORT_ALLIANCE_FRANCE", 
    "CLASSES_SHORT_ALLIANCE_GERMANY", 
    "CLASSES_SHORT_ALLIANCE_USA", 
    "CLASSES_SHORT_ALLIANCE_USSR", 
    "CLASSES_SHORT_AT_SPG", 
    "CLASSES_SHORT_ENUM", 
    "CLASSES_SHORT_HEAVYTANK", 
    "CLASSES_SHORT_LIGHTTANK", 
    "CLASSES_SHORT_MEDIUMTANK", 
    "CLASSES_SHORT_SPG", 
    "CLASSES_SPG", 
    "COMMON_PREMIUMBUY", 
    "COMMON_PREMIUMCONTINUE", 
    "CONTEXTMENU_ACCEPTINVITATIONTOSQUAD", 
    "CONTEXTMENU_ADDTOFRIENDS", 
    "CONTEXTMENU_ADDTOIGNORED", 
    "CONTEXTMENU_APPEAL", 
    "CONTEXTMENU_ASSIGNOFFICER", 
    "CONTEXTMENU_ASSIGNPRIVATE", 
    "CONTEXTMENU_BOT", 
    "CONTEXTMENU_BOTNOACTIONS", 
    "CONTEXTMENU_BUY", 
    "CONTEXTMENU_BUYANDEQUIP", 
    "CONTEXTMENU_BUYORTRADEIN", 
    "CONTEXTMENU_CANCELBUY", 
    "CONTEXTMENU_CLANINFO", 
    "CONTEXTMENU_COMMENDBACK", 
    "CONTEXTMENU_COMMENDFIRST", 
    "CONTEXTMENU_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.NATION_CHANGE_VIEWED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

nation_change_viewed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_PostProgressionContextMenuHandler__addBuyOption", 
    "_PostProgressionContextMenuHandler__addCompareOption", 
    "_PostProgressionContextMenuHandler__addNationChangeOption", 
    "_PostProgressionContextMenuHandler__addSelectOption", 
    "_PostProgressionContextMenuHandler__addSellOption", 
    "_PostProgressionContextMenuHandler__addSeparator", 
    "_PostProgressionContextMenuHandler__addStatsOption", 
    "_PostProgressionContextMenuHandler__cmpBasket", 
    "_PostProgressionContextMenuHandler__hangarSpace", 
    "_PostProgressionContextMenuHandler__isCollectibleVehicleEnabled", 
    "_PostProgressionContextMenuHandler__itemsCache", 
    "_PostProgressionContextMenuHandler__lobbyContext", 
    "_PostProgressionContextMenuHandler__vehicleWasInBattle", 
    "_clearFlashValues", 
    "_generateOptions", 
    "_initFlashValues", 
    "buyVehicle", 
    "changeVehicleNation", 
    "compareVehicle", 
    "getVehCD", 
    "getVehInvID", 
    "selectVehicle"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addBuyOption

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addCompareOption

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addNationChangeOption

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addSelectOption

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addSellOption

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options, isPrevSeparator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addStatsOption

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__isCollectibleVehicleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__vehicleWasInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._clearFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.buyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.changeVehicleNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.compareVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.getVehCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.getVehInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.selectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_generateOptions", 
    "buyVehicle", 
    "getVehCD", 
    "getVehInvID", 
    "itemsCache", 
    "sellVehicle", 
    "showVehicleInfo", 
    "showVehicleStats"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler", 
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.buyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.getVehCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.getVehInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.sellVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.showVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.showVehicleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.VEHICLE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BLUEPRINT", 
    "BUY", 
    "CHECK", 
    "COMPARE", 
    "CREATE_PLAYLIST", 
    "EXCHANGE", 
    "GO_TO_COLLECTION", 
    "INFO", 
    "MANAGE_PLAYLISTS", 
    "NATION_CHANGE", 
    "POST_PROGRESSION", 
    "PREVIEW", 
    "REMOVE", 
    "RENEW", 
    "RESEARCH", 
    "SELECT", 
    "SELL", 
    "STATS", 
    "TELECOM_RENT", 
    "UNCHECK", 
    "UNLOCK", 
    "VEH_SKILL_TREE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.canBuyGoldForVehicleThroughWeb

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.isAvailableForPurchase

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.space (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.spaceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.spacePath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.inited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler - **INHERITS** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler - **INHERITS** -> gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.getVehCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.showVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.showVehicleStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.getVehInvID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.sellVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler.buyVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.SimpleVehicleCMHandler._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.VEHICLE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._clearFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addSeparator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addNationChangeOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.getVehInvID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addSellOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.buyVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addBuyOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.selectVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.getVehCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addSelectOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__vehicleWasInBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__isCollectibleVehicleEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addStatsOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.compareVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler.changeVehicleNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.PostProgressionContextMenuHandler._PostProgressionContextMenuHandler__addCompareOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cm_handlers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)