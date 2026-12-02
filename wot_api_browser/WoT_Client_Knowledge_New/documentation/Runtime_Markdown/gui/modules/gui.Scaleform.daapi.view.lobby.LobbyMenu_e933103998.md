# gui.Scaleform.daapi.view.lobby.LobbyMenu

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.LobbyMenu
- **Objects:** 308
- **Updated:** 2026-12-02 11:01:01

## Objects

### gui.Scaleform.daapi.view.lobby.LobbyMenu

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/LobbyMenu.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "AccountSettings", 
    "BigWorld", 
    "DIALOG_BUTTON_ID", 
    "DialogsInterface", 
    "EVENT_BUS_SCOPE", 
    "GLOBAL_FLAG", 
    "GUI_SETTINGS", 
    "IGameplayLogic", 
    "IGuiLoader", 
    "ILobbyContext", 
    "IManualController", 
    "IPromoController", 
    "LOBBY_MENU_MANUAL_TRIGGER_SHOWN", 
    "LobbyMenu", 
    "LobbyMenuMeta", 
    "LobbySubViewEnv", 
    "MENU_CONSTANTS", 
    "R", 
    "RES_ICONS", 
    "SFViewLoadParams", 
    "VIEW_ALIAS", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "constants", 
    "dependency", 
    "dialogs", 
    "event_dispatcher", 
    "events", 
    "g_eventBus", 
    "getCountNewSettings", 
    "getFullClientVersion", 
    "getTutorialGlobalStorage", 
    "icons", 
    "prbEntityProperty", 
    "showHangar", 
    "text_styles", 
    "viewitems", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.DIALOG_BUTTON_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CLOSE", 
    "HYPERLINK", 
    "SUBMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.LobbyMenu.GLOBAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BADGE_PAGE_HAS_NEW_SUFFIX_BADGE", 
    "COLLECTIBLE_VEHICLE_PREVIEW_ENABLED", 
    "DOGTAGS_ENABLED", 
    "HANGAR_VEH_POST_PROGRESSION_PURCHASABLE", 
    "HAVE_NEW_ANIMATED_DOGTAG", 
    "HAVE_NEW_BADGE", 
    "HAVE_NEW_SUFFIX_BADGE", 
    "LOBBY_MENU_ITEM_MANUAL", 
    "MAY_PAWN_PERSONAL_MISSION", 
    "RESEARCH_VEH_POST_PROGRESSION_PURCHASABLE", 
    "UNLOCKED_3D_CUSTOMIZATION", 
    "VEH_POST_PROGRESSION_ENABLED", 
    "VISITED_ACHIEVEMENTS_FROM_NOTIFICATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.GUI_SETTINGS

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

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.addOneshotObserver

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.addStateEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.addStateExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.addStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.goToLoginByDisconnectRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.goToLoginByError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.goToLoginByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.goToLoginByKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.goToLoginByRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.quitFromGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.removeStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader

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

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "getNewContentCount", 
    "getView", 
    "isActivated", 
    "pageFilter", 
    "show"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.getNewContentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.isActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.pageFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pageType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "getPromoCount", 
    "getUrlWithAuthParams", 
    "isActive", 
    "isPromoOpen", 
    "isTeaserOpen", 
    "onNewTeaserReceived", 
    "onPromoCountChanged", 
    "onTeaserClosed", 
    "onTeaserShown", 
    "setNewTeaserData", 
    "setUnreadPromoCount", 
    "showFieldPost", 
    "showLastTeaserPromo", 
    "showPromo", 
    "subscribePresenter", 
    "unsubscribePresenter"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.getPromoCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.getUrlWithAuthParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.isPromoOpen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.isTeaserOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.setNewTeaserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.setUnreadPromoCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.showFieldPost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.showLastTeaserPromo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.showPromo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.subscribePresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presentCb)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.unsubscribePresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presentCb)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LOBBY_MENU_MANUAL_TRIGGER_SHOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lobby_menu_manual_trigger_shown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_LobbyMenu__addListeners", 
    "_LobbyMenu__isInQueue", 
    "_LobbyMenu__onServerSettingChanged", 
    "_LobbyMenu__removeListeners", 
    "_LobbyMenu__setPostButtonsIcons", 
    "_LobbyMenu__showLobbyMenu", 
    "_LobbyMenu__updateManualBtn", 
    "_LobbyMenu__updateNewSettingsCount", 
    "_LobbyMenu__updatePostButton", 
    "_LobbyMenu__updateUIState", 
    "_LobbyMenu__updateVersionState", 
    "_dispose", 
    "_populate", 
    "cancelClick", 
    "gameplay", 
    "gui", 
    "lobbyContext", 
    "logoffClick", 
    "manualClick", 
    "manualController", 
    "onCounterNeedUpdate", 
    "onEscapePress", 
    "onWindowClose", 
    "postClick", 
    "prbEntity", 
    "promo", 
    "quitClick", 
    "refuseTraining", 
    "settingsClick", 
    "showLegal", 
    "toReportContent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.LobbyMenuMeta.LobbyMenuMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__setPostButtonsIcons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__showLobbyMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__updateManualBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__updateNewSettingsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__updatePostButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__updateUIState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__updateVersionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.cancelClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.logoffClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.manualClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.onCounterNeedUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.onEscapePress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.postClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.quitClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.refuseTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.settingsClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.showLegal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.toReportContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "as_removeCounterS", 
    "as_setCopyrightS", 
    "as_setCounterS", 
    "as_setManualButtonIconS", 
    "as_setMenuStateS", 
    "as_setPostButtonIconsS", 
    "as_setPostButtonVisibleS", 
    "as_setVersionMessageS", 
    "as_showManualButtonS", 
    "as_showVersionS", 
    "cancelClick", 
    "logoffClick", 
    "manualClick", 
    "onCounterNeedUpdate", 
    "onEscapePress", 
    "postClick", 
    "quitClick", 
    "refuseTraining", 
    "settingsClick", 
    "showLegal", 
    "toReportContent"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_removeCounterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, counters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setCopyrightS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, copyrightVal, reportContent, legalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setCounterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, counters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setManualButtonIconS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setMenuStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setPostButtonIconsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconClose, iconOpen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setPostButtonVisibleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setVersionMessageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_showManualButtonS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_showVersionS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.cancelClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.logoffClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.manualClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.onCounterNeedUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.onEscapePress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.postClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.quitClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.refuseTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.settingsClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.showLegal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.toReportContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbySubViewEnv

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

### gui.Scaleform.daapi.view.lobby.LobbyMenu.MENU_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_HIDE_ALL", 
    "STATE_HIDE_SERVER_STATS_ITEM", 
    "STATE_SHOW_ALL", 
    "STATE_SHOW_SERVER_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.R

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

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.VIEW_ALIAS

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

### gui.Scaleform.daapi.view.lobby.LobbyMenu.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.getCountNewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.getFullClientVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.getTutorialGlobalStorage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.getView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.getNewContentCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.isActivated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.pageFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbySubViewEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyMenu - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.DIALOG_BUTTON_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.refuseTraining (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.manualClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_showVersionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.cancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.postClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setVersionMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.onEscapePress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_showManualButtonS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.settingsClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.quitClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_removeCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.showLegal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setPostButtonVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.toReportContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setPostButtonIconsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setManualButtonIconS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setMenuStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.onCounterNeedUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.logoffClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setCopyrightS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.tick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.MENU_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.setUnreadPromoCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.showPromo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.setNewTeaserData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.isPromoOpen (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.showLastTeaserPromo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.subscribePresenter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.isTeaserOpen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.unsubscribePresenter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.getUrlWithAuthParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.getPromoCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.showFieldPost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu - **IMPORTS** -> gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyMenu - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **INHERITS** -> gui.Scaleform.daapi.view.meta.LobbyMenuMeta.LobbyMenuMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.refuseTraining (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.logoffClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.cancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.onCounterNeedUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.prbEntity (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__showLobbyMenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__updateNewSettingsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__updateVersionState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__updateManualBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.manualClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.postClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__isInQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.onEscapePress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__updatePostButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__addListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__updateUIState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.showLegal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.toReportContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.settingsClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.quitClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__setPostButtonsIcons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__removeListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyMenu - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyMenu - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.GLOBAL_FLAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyMenu - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyMenu.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)