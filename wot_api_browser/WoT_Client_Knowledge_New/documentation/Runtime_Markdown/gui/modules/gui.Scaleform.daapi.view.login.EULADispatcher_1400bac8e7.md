# gui.Scaleform.daapi.view.login.EULADispatcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.login.EULADispatcher
- **Objects:** 134
- **Updated:** 2026-12-02 11:02:39

## Objects

### gui.Scaleform.daapi.view.login.EULADispatcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/login/EULADispatcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "CloseWindowEvent", 
    "EULADispatcher", 
    "EULAVersionLoader", 
    "EULA_FILE_PATH", 
    "EULA_TEMPLATES_FILE_PATH", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "EventSystemEntity", 
    "GUI_SETTINGS", 
    "IDemoAccCompletionController", 
    "ILobbyContext", 
    "ISettingsCore", 
    "ISteamCompletionController", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "LoadViewEvent", 
    "ResMgr", 
    "SFViewLoadParams", 
    "VERSION_TAG", 
    "VIEW_ALIAS", 
    "Waiting", 
    "_ChapterTemplate", 
    "_ContentTemplate", 
    "_LicenseXMLProcessor", 
    "_LinkTemplate", 
    "_TagTemplate", 
    "_TitleTemplate", 
    "absolute_import", 
    "adisp_async", 
    "dependency", 
    "getClientLanguage", 
    "makeHtmlString"
  ]
}

### gui.Scaleform.daapi.view.login.EULADispatcher.CloseWindowEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BUY_VEHICLE_VIEW_CLOSED", 
    "ELITE_WINDOW_CLOSED", 
    "EULA_CLOSED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_EULADispatcher__onEulaClosed", 
    "_EULADispatcher__readEULAFull", 
    "_EULADispatcher__readEULAShort", 
    "_EULADispatcher__saveVersionFile", 
    "_demoAccController", 
    "_populate", 
    "_steamRegistrationCtrl", 
    "fini", 
    "lobbyContext", 
    "onEULAClosed", 
    "processLicense", 
    "settingsCore"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher._EULADispatcher__onEulaClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher._EULADispatcher__readEULAFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher._EULADispatcher__readEULAShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher._EULADispatcher__saveVersionFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher.onEULAClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher.processLicense

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.EULAVersionLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "loadXMLVersion", 
    "xmlVersion"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.login.EULADispatcher.EULAVersionLoader.loadXMLVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.EULAVersionLoader"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.EULAVersionLoader.xmlVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.EULAVersionLoader"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.EULA_FILE_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

text/EULA.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.EULA_TEMPLATES_FILE_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/EULA_templates.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.login.EULADispatcher.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.Scaleform.daapi.view.login.EULADispatcher.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.Event"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.EventSystemEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "addListener", 
    "addRestriction", 
    "fireEvent", 
    "removeListener", 
    "removeRestriction"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity"
  ]
}

### gui.Scaleform.daapi.view.login.EULADispatcher.EventSystemEntity.addListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.EventSystemEntity"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.login.EULADispatcher.EventSystemEntity.addRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.EventSystemEntity"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.EventSystemEntity.fireEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.EventSystemEntity"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.EventSystemEntity.removeListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.EventSystemEntity"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.login.EULADispatcher.EventSystemEntity.removeRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.EventSystemEntity"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.GUI_SETTINGS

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

### gui.Scaleform.daapi.view.login.EULADispatcher.IDemoAccCompletionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isDemoAccount", 
    "isDemoAccountOnce", 
    "isInDemoAccRegistration"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.login.EULADispatcher.IDemoAccCompletionController.isDemoAccount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.IDemoAccCompletionController"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.IDemoAccCompletionController.isDemoAccountOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.IDemoAccCompletionController"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.IDemoAccCompletionController.isInDemoAccRegistration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.IDemoAccCompletionController"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext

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

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore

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

### gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isAddEmailOverlayShown", 
    "isConfirmEmailOverlayAllowed", 
    "isLockNotificationManagerNeeded", 
    "isSteamAccount", 
    "setAddEmailOverlayShown", 
    "setConfirmEmailOverlayAllowed"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController.isAddEmailOverlayShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController.isConfirmEmailOverlayAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController.isLockNotificationManagerNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController.isSteamAccount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController.setAddEmailOverlayShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController.setConfirmEmailOverlayAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAllowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.login.EULADispatcher.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.login.EULADispatcher.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.login.EULADispatcher.LoadViewEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### gui.Scaleform.daapi.view.login.EULADispatcher.SFViewLoadParams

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

### gui.Scaleform.daapi.view.login.EULADispatcher.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.VERSION_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

showLicense

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.VIEW_ALIAS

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

### gui.Scaleform.daapi.view.login.EULADispatcher.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.login.EULADispatcher.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.Waiting"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.Waiting"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.Waiting"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.Waiting"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.Waiting"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.Waiting"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.Waiting"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.Waiting"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.Waiting"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.Waiting"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.Waiting"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.Waiting"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.Waiting"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.Waiting"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.Waiting"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher.Waiting"
}

### gui.Scaleform.daapi.view.login.EULADispatcher._ChapterTemplate

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "execute"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.login.EULADispatcher._ChapterTemplate.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, processor, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher._ChapterTemplate"
}

### gui.Scaleform.daapi.view.login.EULADispatcher._ContentTemplate

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "execute"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.login.EULADispatcher._TagTemplate"
  ]
}

### gui.Scaleform.daapi.view.login.EULADispatcher._ContentTemplate.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, processor, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher._ContentTemplate"
}

### gui.Scaleform.daapi.view.login.EULADispatcher._LicenseXMLProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_LicenseXMLProcessor__loadTemplates", 
    "_LicenseXMLProcessor__templates", 
    "execute"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.login.EULADispatcher._LicenseXMLProcessor._LicenseXMLProcessor__loadTemplates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher._LicenseXMLProcessor"
}

### gui.Scaleform.daapi.view.login.EULADispatcher._LicenseXMLProcessor.execute

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher._LicenseXMLProcessor"
}

### gui.Scaleform.daapi.view.login.EULADispatcher._LinkTemplate

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "execute"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.login.EULADispatcher._TagTemplate"
  ]
}

### gui.Scaleform.daapi.view.login.EULADispatcher._LinkTemplate.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, processor, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher._LinkTemplate"
}

### gui.Scaleform.daapi.view.login.EULADispatcher._TagTemplate

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "execute"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.login.EULADispatcher._TagTemplate.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, processor, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher._TagTemplate"
}

### gui.Scaleform.daapi.view.login.EULADispatcher._TitleTemplate

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "execute"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.login.EULADispatcher._TagTemplate"
  ]
}

### gui.Scaleform.daapi.view.login.EULADispatcher._TitleTemplate.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, processor, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.EULADispatcher._TitleTemplate"
}

### gui.Scaleform.daapi.view.login.EULADispatcher.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.login.EULADispatcher.getClientLanguage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.login.EULADispatcher.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.CloseWindowEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher - **INHERITS** -> gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher._EULADispatcher__onEulaClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher._EULADispatcher__readEULAFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher.onEULAClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher.processLicense (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher._EULADispatcher__saveVersionFile (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.EULADispatcher._EULADispatcher__readEULAShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.EULADispatcher._LinkTemplate - **INHERITS** -> gui.Scaleform.daapi.view.login.EULADispatcher._TagTemplate (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.EULADispatcher._LinkTemplate - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher._LinkTemplate.execute (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.EULADispatcher.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.cancelCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.isOpened (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.rollback (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.isResumeLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.snapshort (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.close (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.resume (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.isSuspended (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.suspend (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.getWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.Waiting.getWaitingView (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.IDemoAccCompletionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.EULADispatcher.IDemoAccCompletionController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.EULADispatcher.IDemoAccCompletionController.isDemoAccount (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.EULADispatcher.IDemoAccCompletionController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.EULADispatcher.IDemoAccCompletionController.isDemoAccountOnce (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.EULADispatcher.IDemoAccCompletionController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.EULADispatcher.IDemoAccCompletionController.isInDemoAccRegistration (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.EULADispatcher.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.EULADispatcher._TagTemplate - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.EULADispatcher._TagTemplate - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher._TagTemplate.execute (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher._TitleTemplate - **INHERITS** -> gui.Scaleform.daapi.view.login.EULADispatcher._TagTemplate (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.EULADispatcher._TitleTemplate - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher._TitleTemplate.execute (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher._ContentTemplate - **INHERITS** -> gui.Scaleform.daapi.view.login.EULADispatcher._TagTemplate (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.EULADispatcher._ContentTemplate - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher._ContentTemplate.execute (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher._LicenseXMLProcessor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.EULADispatcher._LicenseXMLProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher._LicenseXMLProcessor._LicenseXMLProcessor__loadTemplates (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher._LicenseXMLProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher._LicenseXMLProcessor.execute (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController.setAddEmailOverlayShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController.setConfirmEmailOverlayAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController.isLockNotificationManagerNeeded (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController.isAddEmailOverlayShown (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController.isSteamAccount (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISteamCompletionController.isConfirmEmailOverlayAllowed (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.EULADispatcher - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.EULADispatcher - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.login.EULADispatcher.LoadViewEvent - **INHERITS** -> gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.EULADispatcher._ChapterTemplate - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.EULADispatcher._ChapterTemplate - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher._ChapterTemplate.execute (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.EventSystemEntity - **INHERITS** -> gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.EULADispatcher.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.EventSystemEntity.addListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.EventSystemEntity.removeRestriction (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.EventSystemEntity.addRestriction (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.EventSystemEntity.fireEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.EventSystemEntity.removeListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.EULAVersionLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.EULADispatcher.EULAVersionLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.EULADispatcher.EULAVersionLoader.xmlVersion (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.EULADispatcher.EULAVersionLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.EULAVersionLoader.loadXMLVersion (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.EULADispatcher.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.EULADispatcher.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.EULADispatcher.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.EULADispatcher.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.EULADispatcher.Event - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.EULADispatcher.Event.clear (Runtime class dictionary)