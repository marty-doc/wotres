# gui.Scaleform.daapi.view.lobby.hangar.Hangar

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.hangar.Hangar
- **Objects:** 350
- **Updated:** 2026-12-02 11:01:25

## Objects

### gui.Scaleform.daapi.view.lobby.hangar.Hangar

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/hangar/Hangar.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 103, 
  "attribute_names": [
    "AccountSettings", 
    "AmmunitionPanelViewEvent", 
    "BATTLE_PASS_CONFIG_NAME", 
    "BigWorld", 
    "CACHE_SYNC_REASON", 
    "CallbackDelayer", 
    "CameraMovementStates", 
    "CameraRelatedEvents", 
    "ClientSelectableCameraObject", 
    "CommonSoundSpaceSettings", 
    "Configs", 
    "DOG_TAGS_CONFIG", 
    "EVENT_BUS_SCOPE", 
    "GLOBAL_FLAG", 
    "GUI_ITEM_TYPE", 
    "HANGAR_ALIASES", 
    "HANGAR_CONSTS", 
    "HANGAR_LOADING_STATE", 
    "Hangar", 
    "HangarMeta", 
    "HangarSoundStates", 
    "HeroTank", 
    "IBattlePassController", 
    "IBattleRoyaleController", 
    "IComp7Controller", 
    "IConnectionManager", 
    "IEpicBattleMetaGameController", 
    "IGlobalListener", 
    "IGuiLoader", 
    "IHangarGuiController", 
    "IHangarSpace", 
    "IIGRController", 
    "IItemsCache", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "ILootBoxSystemController", 
    "IMapboxController", 
    "IMarathonEventsController", 
    "IOffersBannerController", 
    "IPromoController", 
    "IRankedBattlesController", 
    "ISettingsCore", 
    "IStatisticsCollector", 
    "LUI_RULES", 
    "LobbySelectableView", 
    "LobbySimpleEvent", 
    "Milestones", 
    "NATION_CHANGE_VIEWED", 
    "NotificationPriorityLevel", 
    "PM_SWITCHES", 
    "POP_UP_CRITERIA", 
    "R", 
    "REQ_CRITERIA", 
    "SETTINGS_SECTIONS", 
    "SFViewLoadParams", 
    "States", 
    "StatesGroup", 
    "SystemMessages", 
    "TOOLTIPS", 
    "TOOLTIPS_CONSTANTS", 
    "TankmanAutoReturn", 
    "URLMacros", 
    "VIEW_ALIAS", 
    "ViewStatus", 
    "Waiting", 
    "WindowFlags", 
    "WindowLayer", 
    "WindowStatus", 
    "_HELP_LAYOUT_RESTRICTED_LAYERS", 
    "_logger", 
    "_ms", 
    "_predicateHelpLayoutRestrictedView", 
    "_predicateHelpLayoutRestrictedWindow", 
    "absolute_import", 
    "backport", 
    "decorators", 
    "dependency", 
    "events", 
    "g_clientUpdateManager", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_playerEvents", 
    "g_prbCtrlEvents", 
    "getChangeNationTooltip", 
    "getTutorialGlobalStorage", 
    "hasVehiclePrestige", 
    "ifComponentAvailable", 
    "isAnyEntryVisible", 
    "isAvailableForVehicle", 
    "logging", 
    "makeTooltip", 
    "nextTick", 
    "partial", 
    "prb_getters", 
    "renewableSubscriptionsConfigSchema", 
    "shared_events", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.CameraMovementStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FROM_OBJECT", 
    "MOVING_TO_OBJECT", 
    "ON_OBJECT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "allCameraObjects", 
    "deselectAll", 
    "hangarSpace", 
    "onDeselect", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onSelect", 
    "setState", 
    "state", 
    "switchCamera"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject.deselectAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject.onDeselect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject.onSelect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject.switchCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.HANGAR_LOADING_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CONNECTED", 
    "COUNT", 
    "DISCONNECTED", 
    "FINISH_LOADING_SPACE", 
    "FINISH_LOADING_TUTORIAL", 
    "FINISH_LOADING_VEHICLE", 
    "HANGAR_READY", 
    "HANGAR_UI_READY", 
    "LOGIN", 
    "QUESTS_SYNC", 
    "SHOW_GUI", 
    "START_LOADING_SPACE", 
    "START_LOADING_TUTORIAL", 
    "START_LOADING_VEHICLE", 
    "TRAINING_UI_READY", 
    "USER_SERVER_SETTINGS_SYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_HeroTank__c11nService", 
    "_HeroTank__getVehicleDescriptorByIntCD", 
    "_HeroTank__isInPreview", 
    "_HeroTank__limitedUIController", 
    "_HeroTank__updateHeroTankVisibility", 
    "_createAppearance", 
    "_hangarSpace", 
    "_heroTankCtrl", 
    "_onVehicleDestroy", 
    "_onVehicleLoaded", 
    "_updateHeroTank", 
    "_updateInteractive", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "recreateVehicle", 
    "removeModelFromScene"
  ], 
  "bases": [
    "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank._HeroTank__getVehicleDescriptorByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank._HeroTank__isInPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank._HeroTank__updateHeroTankVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank._createAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank._onVehicleDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank._onVehicleLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank._updateHeroTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank._updateInteractive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank.recreateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank.removeModelFromScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 114, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController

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

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.addProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.addVisitedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.forceUpdateProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.getPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.getProgressionRestartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.getUnseenItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.handleSurveyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.isMapVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.isMapboxMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.isMapboxPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.removeProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.selectMapboxBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.setPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, numBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.showMapboxInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.showSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.surveyManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.LobbySimpleEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_RESULTS_POSTED", 
    "BATTLE_RESULTS_PROCESSED", 
    "BATTLE_RESULTS_SHOW_QUEST", 
    "CHANGE_SOUND_ENVIRONMENT", 
    "CLOSE_HELPLAYOUT", 
    "EVENTS_UPDATED", 
    "HIDE_HANGAR", 
    "NOTIFY_CURSOR_DRAGGING", 
    "NOTIFY_CURSOR_OVER_3DSCENE", 
    "NOTIFY_SPACE_MOVED", 
    "PREMIUM_BOUGHT", 
    "PREMIUM_XP_BONUS_CHANGED", 
    "SHOW_HELPLAYOUT", 
    "UPDATE_TANK_PARAMS", 
    "VEHICLE_PREVIEW_HIDDEN", 
    "WAITING_HIDDEN", 
    "WAITING_SHOWN"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.Milestones

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "CONNECTION", 
    "DISCOUNTS", 
    "DOSSIER", 
    "ENTER", 
    "HANGAR_READY", 
    "HANGAR_SPACE", 
    "HANGAR_SPACE_VEHICLE", 
    "HANGAR_UI_READY", 
    "INVENTORY", 
    "LOAD_CONTENT", 
    "ONBOARDING_ENQUEUED", 
    "PLAYER_DATA", 
    "RECYCLE_BIN", 
    "SAVING_PDC", 
    "SHOP", 
    "SYNCHRONIZE", 
    "UPDATE_VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.Milestones._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.Milestones"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.NotificationPriorityLevel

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

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.NotificationPriorityLevel"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.POP_UP_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.StatesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "HANGAR_FILTERED", 
    "HANGAR_PLACE", 
    "HANGAR_PLACE_BATTLE_PASS", 
    "HANGAR_PLACE_TASKS", 
    "OVERLAY_HANGAR_GENERAL", 
    "VIDEO_OVERLAY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS_CONSTANTS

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

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TankmanAutoReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.tankman.TankmanReturn"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TankmanAutoReturn._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TankmanAutoReturn"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.TankmanAutoReturn._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.Hangar.TankmanAutoReturn"
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.WindowStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar._logger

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

### gui.Scaleform.daapi.view.lobby.hangar.Hangar._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.getTutorialGlobalStorage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.ifComponentAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (componentType=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.partial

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

### gui.Scaleform.daapi.view.lobby.hangar.Hangar.renewableSubscriptionsConfigSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isPaused (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isBought (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.showSurvey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMapboxController.surveyManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TankmanAutoReturn - **INHERITS** -> gui.shared.gui_items.processors.tankman.TankmanReturn (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TankmanAutoReturn - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TankmanAutoReturn._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TankmanAutoReturn - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.TankmanAutoReturn._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CameraMovementStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.LobbySimpleEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject - **INHERITS** -> ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject.state (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ClientSelectableCameraObject.setState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank - **INHERITS** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank.onMouseClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank.recreateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank._onVehicleDestroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank.removeModelFromScene (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank._HeroTank__isInPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank._updateInteractive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank.onEnterWorld (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank._updateHeroTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank.onLeaveWorld (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank._HeroTank__updateHeroTankVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank._onVehicleLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank._createAppearance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HeroTank._HeroTank__getVehicleDescriptorByIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.StatesGroup - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.NotificationPriorityLevel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HANGAR_LOADING_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar - **EXPOSES_RUNTIME_INSTANCE** -> renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Milestones - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Milestones - **INHERITS** -> gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Milestones - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Milestones._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.fightClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.getModeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IBattleRoyaleController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.CallbackDelayer.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager.isConnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager.areaID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager.loginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager.disconnect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager.databaseID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.LobbySelectableView - **INHERITS** -> gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.LobbySelectableView - **INHERITS** -> hangar_selectable_objects.interfaces.ISelectableLogicCallback (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.LobbySelectableView._highlight3DEntityAndShowTT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.LobbySelectableView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.LobbySelectableView.onHighlight3DEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.LobbySelectableView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.LobbySelectableView._activateSelectableLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.LobbySelectableView._deactivateSelectableLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.LobbySelectableView._createSelectableLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.LobbySelectableView._fade3DEntityAndHideTT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.LobbySelectableView.onFade3DEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.URLMacros - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.URLMacros - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.URLMacros.parse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.URLMacros - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.URLMacros.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.URLMacros - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.URLMacros - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.URLMacros.hasMarcos (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.URLMacros - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.URLMacros._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.GLOBAL_FLAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CameraRelatedEvents - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector.getStatistics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector.update (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector.getSessionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarSoundStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarSoundStates - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarSoundStates._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting.cancelCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting.isOpened (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting.rollback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting.isResumeLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting.snapshort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting.close (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting.hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting.resume (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting.isSuspended (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting.suspend (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting.getWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting.getWaitingView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarGuiController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarGuiController.sfController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarGuiController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarGuiController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.PM_SWITCHES - **INHERITS** -> potapov_quests.PQ_SWITCHES (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.space (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.spaceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.spacePath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.inited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta.showHelpLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta.as_setControlsVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta.as_animateHangarViewsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta.as_hide3DSceneTooltipS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta.as_updateCarouselEventEntryStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta.as_showTeaserS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta.onEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta.onTeaserClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta.as_showHelpLayoutS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta.hideTeaser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta.as_setupAmmunitionPanelS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta.as_setEventTournamentBannerVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta.as_setCarouselS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta.as_setCarouselEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta.closeHelpLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta.as_setVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta.as_setTeaserTimerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta.as_hideTeaserTimerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta.as_setPrestigeWidgetVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta.as_show3DSceneTooltipS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta.as_updateHangarComponentsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.HangarMeta.as_closeHelpLayoutS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Configs - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Configs._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.SETTINGS_SECTIONS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HANGAR_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController.getMarathons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController.addMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController.getTokensData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController.isAnyActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController.getFirstEnabledMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController.doesShowAnyMissionsTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController.getMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController.delMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController.getPrefix (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController.getPrimaryMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController.getVisibleInPostBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IMarathonEventsController.getQuestsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController.setUnreadPromoCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController.showPromo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController.setNewTeaserData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController.isPromoOpen (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController.showLastTeaserPromo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController.subscribePresenter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController.isTeaserOpen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController.unsubscribePresenter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController.getUrlWithAuthParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController.getPromoCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IPromoController.showFieldPost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IOffersBannerController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IOffersBannerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IOffersBannerController.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IOffersBannerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IOffersBannerController.showBanners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IOffersBannerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IOffersBannerController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IOffersBannerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IOffersBannerController.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IOffersBannerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IOffersBannerController.hideBanners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IIGRController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IIGRController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IIGRController.getXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IIGRController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IIGRController.getRoomType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.States - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.subModes (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.rating (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.isQualificationActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.bans (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.isElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.qualificationState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.progression (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.isModePrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.leaderboard (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.isOffline (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.getViewData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.isFrozen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.banDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.activityPoints (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.battleModifiers (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.getRanksConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IComp7Controller.isBanned (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.AmmunitionPanelViewEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController.isInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController.version (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **INHERITS** -> gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **INHERITS** -> gui.Scaleform.daapi.view.meta.HangarMeta.HangarMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__updatePrestigeProgressWidget (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar.crewWidget (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__updateParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__onVehicleClientStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__updateDogTagsState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__handleSelectedEntityUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__updateCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__updateHeaderComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__onIgrTypeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__updateVehicleInResearchPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._fade3DEntityAndHideTT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar.onRankedUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__onVehicleLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__onInventoryUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar.onTeaserClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__checkVehicleCameraState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__updateAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__onUnitJoined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._highlight3DEntityAndShowTT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar.ammoPanel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar.alertMessage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar.onEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__updateEasyTankEquipState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._packBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar.researchPanel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__onResetUnitJoiningProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__returnCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar.paramsPanel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar.onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__onSpaceCreate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__onSpaceRefresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__onEntityUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__onVehicleLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__updateNavigationInResearchPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar.headerComponent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar.onDequeued (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__updateAlertMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar.carouselComponent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__onPrebattleInvitationAccepted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__onWaitingShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__updateCarouselEventEntryState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__oAmmunitionPanelViewClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__updateAmmoPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar.closeHelpLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar.animateHangarSubItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar.showHelpLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar.onEnqueued (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__switchCarousels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar.onUnitPlayersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar.hideTeaser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__onEntityChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__handleFightButtonUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__onCurrentVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__updateAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__updateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__onEpicBattleUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__onWindowLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._onConfigModelUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__updateCustomizationHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.Hangar._Hangar__onOptDeviceClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.Hangar.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)