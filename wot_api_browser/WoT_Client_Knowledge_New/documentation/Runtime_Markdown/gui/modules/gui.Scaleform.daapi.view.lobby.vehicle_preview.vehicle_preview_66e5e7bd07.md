# gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview
- **Objects:** 350
- **Updated:** 2026-12-02 11:02:35

## Objects

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 81, 
  "attribute_names": [
    "AccountSettings", 
    "BigWorld", 
    "BuyVehicleWindow", 
    "COMMON_VEHICLE_PREVIEW_SOUND_SPACE", 
    "CameraMovementStates", 
    "CameraRelatedEvents", 
    "DOG", 
    "EVENT_BUS_SCOPE", 
    "GLOBAL_FLAG", 
    "GUI_ITEM_TYPE", 
    "HeroTank", 
    "IGuiLoader", 
    "IHangarSpace", 
    "IHeroTankController", 
    "IItemsCache", 
    "ISettingsCore", 
    "IVehicleComparisonBasket", 
    "ItemPackEntry", 
    "ItemPackType", 
    "ItemPackTypeGroup", 
    "LobbySelectableView", 
    "MONEY_UNDEFINED", 
    "OFFER_CHANGED_EVENT", 
    "PERSONAL_MISSIONS_ALIASES", 
    "PREVIEW_INFO_PANEL_IDX", 
    "PostBattleResultsEntryState", 
    "PreviewSelectableLogic", 
    "QUEUE_TYPE", 
    "R", 
    "RESEARCH_PREVIEW_SOUND_SPACE", 
    "RES_ICONS", 
    "SHOP_PREVIEW_SOUND_SPACE", 
    "ShopCloseItemStates", 
    "SoundGroups", 
    "TOOLTIPS_CONSTANTS", 
    "UI_STORAGE_KEYS", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_PREVIEW_ALIASES", 
    "VEHICLE_PREVIEW_SOUND_SPACE", 
    "VEHPREVIEW_CONSTANTS", 
    "VEH_COMPARE", 
    "VIEW_ALIAS", 
    "VehiclePreview", 
    "VehiclePreviewMeta", 
    "ViewEventType", 
    "_BACK_BTN_LABELS", 
    "_TABS_DATA", 
    "_getModulesTabIdx", 
    "_isCollectibleVehicleWithModules", 
    "_isPostProgressionBulletVisible", 
    "_ms", 
    "_updateCollectorHintParameters", 
    "_updatePostProgressionParameters", 
    "absolute_import", 
    "addBuiltInEquipment", 
    "backport", 
    "deepcopy", 
    "dependency", 
    "event_dispatcher", 
    "events", 
    "g_clientUpdateManager", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_prbLoader", 
    "getActiveOffer", 
    "getHeroTankPreviewParams", 
    "getLobbyStateMachine", 
    "getPreviewUILoggers", 
    "getRoleTextWithIcon", 
    "getTutorialGlobalStorage", 
    "itertools", 
    "makeHtmlString", 
    "resolveStateTooltip", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.BuyVehicleWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.CameraMovementStates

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.DOG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dog

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank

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

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._HeroTank__getVehicleDescriptorByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._HeroTank__isInPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._HeroTank__updateHeroTankVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._createAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._onVehicleDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._onVehicleLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._updateHeroTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._updateInteractive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.recreateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.removeModelFromScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

**Additional Topics:** Entities and Components

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

**Additional Topics:** Entities and Components

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

**Additional Topics:** Camera and View

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getCurrentFromBoxes", 
    "getCurrentRelatedURL", 
    "getCurrentShopUrl", 
    "getCurrentTankCD", 
    "getCurrentTankCrew", 
    "getCurrentTankStyleId", 
    "getCurrentVehicleName", 
    "getRandomTankCD", 
    "isEnabled", 
    "onInteractive", 
    "onUpdated", 
    "setDebugTankCD", 
    "setEnabled", 
    "setInteractive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.getCurrentFromBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.getCurrentRelatedURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.getCurrentShopUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.getCurrentTankCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.getCurrentTankCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.getCurrentTankStyleId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.getCurrentVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.getRandomTankCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.setDebugTankCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, debugTankCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.setInteractive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.addVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.addVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.applyNewParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.cloneVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.getVehicleAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.getVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.isFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.isReadyToAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.maxVehiclesToCompare

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.removeAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.removeVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.revertVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ItemPackEntry(type, id, count, groupID, compensation, iconSource, title, description, extra)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "compensation", 
    "count", 
    "description", 
    "extra", 
    "groupID", 
    "iconSource", 
    "id", 
    "title", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ItemPackEntry object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ItemPackEntry object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry.compensation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry.count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry.description

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry.extra

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry.groupID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry.iconSource

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry.title

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 92, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ATTACHMENT", 
    "BADGE", 
    "BLUEPRINT", 
    "BLUEPRINT_ANY", 
    "BLUEPRINT_INTELEGENCE_DATA", 
    "BLUEPRINT_NATIONAL", 
    "BLUEPRINT_NATIONAL_ANY", 
    "BLUEPRINT_NATIONAL_RANDOM", 
    "CAMOUFLAGE_ALL", 
    "CAMOUFLAGE_DESERT", 
    "CAMOUFLAGE_SUMMER", 
    "CAMOUFLAGE_WINTER", 
    "CREW_100", 
    "CREW_50", 
    "CREW_75", 
    "CREW_BOOK", 
    "CREW_BOOK_BROCHURE", 
    "CREW_BOOK_BROCHURE_RANDOM", 
    "CREW_BOOK_CREW_BOOK", 
    "CREW_BOOK_GUIDE", 
    "CREW_BOOK_GUIDE_RANDOM", 
    "CREW_BOOK_MANUAL_RANDOM", 
    "CREW_BOOK_PERSONAL_BOOK", 
    "CREW_BOOK_RANDOM", 
    "CREW_BOOK_UNIVERSAL_BOOK", 
    "CREW_BOOK_UNIVERSAL_BROCHURE", 
    "CREW_BOOK_UNIVERSAL_GUIDE", 
    "CREW_BUNDLE", 
    "CREW_CUSTOM", 
    "CUSTOM_BATTLE_PASS_POINTS", 
    "CUSTOM_BPCOIN", 
    "CUSTOM_CREDITS", 
    "CUSTOM_CREW_100", 
    "CUSTOM_CRYSTAL", 
    "CUSTOM_EQUIP_COIN", 
    "CUSTOM_EQUIP_COIN_EXTERNAL", 
    "CUSTOM_EVENT_COIN", 
    "CUSTOM_EVENT_COIN_EXTERNAL", 
    "CUSTOM_FREE_XP", 
    "CUSTOM_GOLD", 
    "CUSTOM_PREMIUM", 
    "CUSTOM_PREMIUM_PLUS", 
    "CUSTOM_REFERRAL_CREW", 
    "CUSTOM_SEVERAL_SLOTS", 
    "CUSTOM_SLOT", 
    "CUSTOM_SUPPLY_POINT", 
    "CUSTOM_X3_CREW_BONUS", 
    "CUSTOM_X5_BATTLE_BONUS", 
    "DECAL_1", 
    "DECAL_2", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KITS", 
    "FRONTLINE_TOKEN", 
    "GOODIE_CREDITS", 
    "GOODIE_CREW_EXPERIENCE", 
    "GOODIE_EXPERIENCE", 
    "GOODIE_FREE_AND_CREW_EXPERIENCE", 
    "GOODIE_FREE_EXPERIENCE", 
    "GOODIE_FRONTLINE_EXPERIENCE", 
    "GOODIE_GOLD", 
    "GOODIE_RECERTIFICATIONFORM", 
    "ITEM_CREW_SKIN", 
    "ITEM_DEVICE", 
    "ITEM_EQUIPMENT", 
    "ITEM_SHELL", 
    "MODIFICATION", 
    "OFFER", 
    "OFFER_BATTLE_BOOSTER", 
    "OFFER_BROCHURE", 
    "PAINT_ALL", 
    "PAINT_DESERT", 
    "PAINT_SUMMER", 
    "PAINT_WINTER", 
    "PERSONAL_NUMBER", 
    "PLAYER_BADGE", 
    "PROJECTION_DECAL", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "SINGLE_ACHIEVEMENTS", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN_INFO", 
    "VEHICLE", 
    "VEHICLE_AT_SPG", 
    "VEHICLE_HEAVY", 
    "VEHICLE_LIGHT", 
    "VEHICLE_MEDIUM", 
    "VEHICLE_SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackTypeGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "CREW", 
    "CREW_BOOKS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DECAL", 
    "DISCOUNT", 
    "GOODIE", 
    "ITEM", 
    "MODIFICATION", 
    "OFFER", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.PERSONAL_MISSIONS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 78, 
  "attribute_names": [
    "AWARDS_1_LINKAGE", 
    "AWARDS_2_LINKAGE", 
    "AWARDS_3_LINKAGE", 
    "AWARDS_4_LINKAGE", 
    "AWARDS_CMP_LINKAGES", 
    "BADGES_1_LINKAGE", 
    "BADGES_2_LINKAGE", 
    "BADGES_3_LINKAGE", 
    "BADGES_4_LINKAGE", 
    "BADGES_5_LINKAGE", 
    "BADGES_CMP_LINKAGES", 
    "CHAIN_BTN_LINKACGE", 
    "FREE_SHEET_PM2_POPOVER", 
    "FREE_SHEET_POPOVER", 
    "OPERATION_COMPLETE_FULL_STATE", 
    "OPERATION_COMPLETE_STATE", 
    "OPERATION_CURRENT_STATE", 
    "OPERATION_DISABLED_STATE", 
    "OPERATION_LOCKED_STATE", 
    "OPERATION_MAIN_AWARD_LINKAGE", 
    "OPERATION_NO_VEHICLE_STATE", 
    "OPERATION_PAUSED_STATE", 
    "OPERATION_POSTPONED_STATE", 
    "OPERATION_STATES", 
    "OPERATION_UNLOCKED_STATE", 
    "PERONAL_MISSIONS_OPERATIONS_SEASON_1_ID", 
    "PERONAL_MISSIONS_OPERATIONS_SEASON_2_ID", 
    "PERONAL_MISSIONS_PM_TYPE_PERSONAL_MISSION_2", 
    "PERONAL_MISSIONS_PM_TYPE_REGULAR", 
    "PERSONAL_MISSIONS2_OPERATIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_AWARDS_VIEW_ALIAS", 
    "PERSONAL_MISSIONS_AWARDS_VIEW_LINKAGE", 
    "PERSONAL_MISSIONS_MAP_VIEW_ALIAS", 
    "PERSONAL_MISSIONS_OPERATIONS", 
    "PERSONAL_MISSIONS_OPERATIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_OPERATION_AWARDS_SCREEN_ALIAS", 
    "PERSONAL_MISSIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_PLAN_AT_SPG_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_HT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_LT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_MT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_OPER_1_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_OPER_2_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_SPG_LINKAGE", 
    "PERSONAL_MISSIONS_QUEST_AWARD_SCREEN_ALIAS", 
    "PERSONAL_MISSION_BROWSER_VIEW_ALIAS", 
    "PERSONAL_MISSION_FIRST_ENTRY_AWARD_VIEW_ALIAS", 
    "PM_S1_PLAN_1_URL", 
    "PM_S1_PLAN_2_URL", 
    "PM_S1_PLAN_3_URL", 
    "PM_S1_PLAN_4_URL", 
    "PM_S1_PLAN_5_URL", 
    "PM_S2_PLAN_1_LINKAGE", 
    "PM_S2_PLAN_1_URL", 
    "PM_S2_PLAN_2_LINKAGE", 
    "PM_S2_PLAN_2_URL", 
    "PM_S2_PLAN_3_LINKAGE", 
    "PM_S2_PLAN_3_URL", 
    "PM_S2_PLAN_4_LINKAGE", 
    "PM_S2_PLAN_4_URL", 
    "POST_BATTLE_STATE_DONE", 
    "POST_BATTLE_STATE_FAILED", 
    "POST_BATTLE_STATE_FULL_DONE", 
    "POST_BATTLE_STATE_IN_PROGRESS", 
    "POST_BATTLE_STATE_NONE", 
    "REGION_COMPLETED", 
    "REGION_DISABLED", 
    "REGION_FULLY_COMPLETED", 
    "REGION_IN_PROGRESS", 
    "REGION_NOT_AVAILABLE", 
    "REGION_NOT_COMPLETED", 
    "REGION_ON_PAUSE", 
    "REGION_STATES", 
    "TANK_GIRLS_POPOVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.PREVIEW_INFO_PANEL_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

previewInfoPanelIdx

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.PreviewSelectableLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_filterEntity"
  ], 
  "bases": [
    "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.PreviewSelectableLogic._filterEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.PreviewSelectableLogic"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.R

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RESEARCH_PREVIEW_SOUND_SPACE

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
      "type": "__builtin__.str"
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.TOOLTIPS_CONSTANTS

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.UI_STORAGE_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ACHIEVEMENT_EDIT_VIEW_VISITED", 
    "AUTO_RELOAD_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOOT_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOT_NPD_SHELLS_MARK_IS_SHOWN", 
    "C11N_VEHICLE_LIST_HINT_ACTION_TAKEN", 
    "DISABLE_ANIMATED_TOOLTIP", 
    "DUAL_ACCURACY_HIGHLIGHTS_COUNTER", 
    "DUAL_GUN_HIGHLIGHTS_COUNTER", 
    "FIELD_POST_HINT_IS_SHOWN", 
    "IS_CONFIRM_EMAIL_OVERLAY_ALLOWED", 
    "LIMITED_UI_ALL_NOVICE_RULES_COMPLETED", 
    "MUTABLE_DAMAGE_SHELL_MARK_IS_SHOWN", 
    "NEW_C11N_SECTION_HINT_ACTION_TAKEN", 
    "ONE_TIME_GIFT_INTRO_SHOWN", 
    "OPTIONAL_DEVICE_SETUP_INTRO_SHOWN", 
    "POST_PROGRESSION_INTRO_SHOWN", 
    "REFERRAL_BUTTON_CIRCLES_SHOWN", 
    "ROCKET_ACCELERATION_HIGHLIGHTS_COUNTER", 
    "STEAM_ADD_EMAIL_OVERLAY_SHOWN", 
    "TURBOSHAFT_HIGHLIGHTS_COUNTER", 
    "TWIN_GUN_HIGHLIGHTS_COUNTER", 
    "VEHICLE_C11N_FILTER_HINT_ACTION_TAKEN", 
    "VEH_PREVIEW_POST_PROGRESSION_BULLET_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VEHICLE_PREVIEW

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 143, 
  "attribute_names": [
    "BUYINGPANEL_ALERTLABEL", 
    "BUYINGPANEL_AVAILABLEFORWOTPLUS", 
    "BUYINGPANEL_BUYBTN_LABEL_BUY", 
    "BUYINGPANEL_BUYBTN_LABEL_BUYITEMPACK", 
    "BUYINGPANEL_BUYBTN_LABEL_EXCHANGE", 
    "BUYINGPANEL_BUYBTN_LABEL_FORCOINSOBTAIN", 
    "BUYINGPANEL_BUYBTN_LABEL_FREEOBTAIN", 
    "BUYINGPANEL_BUYBTN_LABEL_OBTAIN", 
    "BUYINGPANEL_BUYBTN_LABEL_OFFSPRING", 
    "BUYINGPANEL_BUYBTN_LABEL_RENT", 
    "BUYINGPANEL_BUYBTN_LABEL_RESEARCH", 
    "BUYINGPANEL_BUYBTN_LABEL_RESTORE", 
    "BUYINGPANEL_BUYBTN_LABEL_TOBOXES", 
    "BUYINGPANEL_COLLECTIBLE_NOTRESEARCHEDVEHICLESWARNING", 
    "BUYINGPANEL_COMPENSATION", 
    "BUYINGPANEL_COMPENSATION_BODY", 
    "BUYINGPANEL_CUSTOMOFFER_BUY", 
    "BUYINGPANEL_CUSTOMOFFER_RESEARCH", 
    "BUYINGPANEL_FROMBOXES_FULLLABEL", 
    "BUYINGPANEL_FROMBOXES_HIGHLIGHTENLABEL", 
    "BUYINGPANEL_FROMBOXES_LABEL", 
    "BUYINGPANEL_FRONTLINEPACK_COUPONLABEL", 
    "BUYINGPANEL_FRONTLINEPACK_TITLELABEL_ACTIVE", 
    "BUYINGPANEL_FRONTLINEPACK_TITLELABEL_INACTIVE", 
    "BUYINGPANEL_FRONTLINEPACK_TITLELABEL_INACTIVE_ADD_DISCOUNT", 
    "BUYINGPANEL_LABEL", 
    "BUYINGPANEL_NOTRESEARCHEDVEHICLEWARNING", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_DESCRIPTION_BODY_CREDITS", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_DESCRIPTION_BODY_GOLD", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_DESCRIPTION_HEADER", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BEST_OFFER", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BEST_OFFER_BODY", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BEST_OFFER_HEADER", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BODY_CYCLESLEFT", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BODY_TIMELEFT", 
    "BUYINGPANEL_OFFER_RENT_LABEL_CYCLE", 
    "BUYINGPANEL_OFFER_RENT_LABEL_CYCLES", 
    "BUYINGPANEL_OFFER_RENT_LABEL_ENUM", 
    "BUYINGPANEL_OFFER_RENT_LABEL_SEASON", 
    "BUYINGPANEL_OFFER_RENT_NAME_CYCLE", 
    "BUYINGPANEL_OFFER_RENT_NAME_CYCLES", 
    "BUYINGPANEL_OFFER_RENT_NAME_ENUM", 
    "BUYINGPANEL_OFFER_RENT_NAME_SEASON", 
    "BUYINGPANEL_OFFER_RENT_TITLE_FRONTLINE_ORDINAL", 
    "BUYINGPANEL_PERSONALTRADEIN_TITLE", 
    "BUYINGPANEL_PRESENT", 
    "BUYINGPANEL_PROGRESSIONSTYLES_CURRENTLEVEL", 
    "BUYINGPANEL_PROGRESSIONSTYLES_NOTIFICATION_REWIND_ENABLE_TEXT", 
    "BUYINGPANEL_PROGRESSIONSTYLES_NOTIFICATION_TEXT", 
    "BUYINGPANEL_STYLE_BUTTON_BUY", 
    "BUYINGPANEL_STYLE_CAPTION_USERMONEY", 
    "BUYINGPANEL_STYLE_DESCRIPTION_MAXLEVEL", 
    "BUYINGPANEL_STYLE_DESCRIPTION_NONPROGRESSION", 
    "BUYINGPANEL_STYLE_DESCRIPTION_WAITING", 
    "BUYINGPANEL_STYLE_STATUS_1", 
    "BUYINGPANEL_STYLE_STATUS_2", 
    "BUYINGPANEL_TRADEINLABEL", 
    "BUYINGPANEL_TRADEIN_EXPIRED", 
    "BUYINGPANEL_TRADEIN_FOOTERNOTE", 
    "BUYINGPANEL_TRADEIN_INVALIDTRADEOFFVEHICLE", 
    "BUYINGPANEL_TRADEIN_NOTAVAILABLETRADEOFFVEHICLES", 
    "BUYINGPANEL_TRADEIN_PERSONALTRADEOFFPRICETEXT", 
    "BUYINGPANEL_TRADEIN_TRADEOFFPRICEFREETEXT", 
    "BUYINGPANEL_TRADEIN_TRADEOFFPRICETEXT", 
    "BUYINGPANEL_UNIQUEVEHICLELABEL", 
    "DISCLAIMER", 
    "DISCLAIMER_BUTTON", 
    "HEADER_BACKBTN_DESCRLABEL_BATTLEMATTERS", 
    "HEADER_BACKBTN_DESCRLABEL_BATTLEMATTERSMAINREWARD", 
    "HEADER_BACKBTN_DESCRLABEL_BLUEPRINTSEXCHANGE", 
    "HEADER_BACKBTN_DESCRLABEL_CLANSUPPLY", 
    "HEADER_BACKBTN_DESCRLABEL_COLLECTIONS", 
    "HEADER_BACKBTN_DESCRLABEL_ENUM", 
    "HEADER_BACKBTN_DESCRLABEL_EVENTPROGRESSION", 
    "HEADER_BACKBTN_DESCRLABEL_FRONTLINE", 
    "HEADER_BACKBTN_DESCRLABEL_HANGAR", 
    "HEADER_BACKBTN_DESCRLABEL_LUNAR_MARATHON", 
    "HEADER_BACKBTN_DESCRLABEL_LUNAR_MARATHON_POST", 
    "HEADER_BACKBTN_DESCRLABEL_MARATHON", 
    "HEADER_BACKBTN_DESCRLABEL_PERSONALAWARDS", 
    "HEADER_BACKBTN_DESCRLABEL_RANKED", 
    "HEADER_BACKBTN_DESCRLABEL_REFERRALPROGRAM", 
    "HEADER_BACKBTN_DESCRLABEL_RESEARCHTREE", 
    "HEADER_BACKBTN_DESCRLABEL_RESOURCEWELL", 
    "HEADER_BACKBTN_DESCRLABEL_SHOP", 
    "HEADER_BACKBTN_DESCRLABEL_SKILLTREEPRESTIGE", 
    "HEADER_BACKBTN_DESCRLABEL_STORAGE", 
    "HEADER_BACKBTN_DESCRLABEL_VEHICLECOMPARE", 
    "HEADER_BACKBTN_LABEL", 
    "HEADER_CLOSEBTN_LABEL", 
    "HEADER_TITLE", 
    "HERO_HEADER_TITLE", 
    "INFOPANEL_COLLECTIBLE_DESC", 
    "INFOPANEL_COLLECTIBLE_TITLE", 
    "INFOPANEL_LEVEL", 
    "INFOPANEL_PREMIUM_BONSTEXT", 
    "INFOPANEL_PREMIUM_BONSTITLE", 
    "INFOPANEL_PREMIUM_BUILTINEQUPMENTTEXT", 
    "INFOPANEL_PREMIUM_BUILTINEQUPMENTTITLE", 
    "INFOPANEL_PREMIUM_CREDITSMULTIPLIER", 
    "INFOPANEL_PREMIUM_CREDITSTEXT", 
    "INFOPANEL_PREMIUM_CREWTRANSFERTEXT", 
    "INFOPANEL_PREMIUM_CREWTRANSFERTITLE", 
    "INFOPANEL_PREMIUM_FREEEXPMULTIPLIER", 
    "INFOPANEL_PREMIUM_FREEEXPTEXT", 
    "INFOPANEL_PREMIUM_NOCREWTRANSFERPENALTYTEXT", 
    "INFOPANEL_PREMIUM_RESERVETEXT", 
    "INFOPANEL_PREMIUM_RESERVETITLE", 
    "INFOPANEL_TAB_BROWSE_NAME", 
    "INFOPANEL_TAB_CREWINFO_LOCKTITLE", 
    "INFOPANEL_TAB_CREWINFO_NAME", 
    "INFOPANEL_TAB_ELITEFACTSHEET_INFO", 
    "INFOPANEL_TAB_ELITEFACTSHEET_TITLE", 
    "INFOPANEL_TAB_FACTSHEET_NAME", 
    "INFOPANEL_TAB_LISTDESC_CREW", 
    "INFOPANEL_TAB_LISTDESC_CREWEQUIPS", 
    "INFOPANEL_TAB_LISTDESC_CREWSKILLS", 
    "INFOPANEL_TAB_LISTDESC_CREWSKILLSEQUIPS", 
    "INFOPANEL_TAB_MODULES_NAME", 
    "INFOPANEL_TAB_MODULES_UNLOCKABLEMODULES", 
    "MODULESPANEL_LABEL", 
    "MODULESPANEL_NOMODULESOPTIONS", 
    "MODULESPANEL_STATUS_TEXT", 
    "MODULESPANEL_TITLE", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_LABEL_BUY", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_TOOLTIP_NOTENOUGHFUNDS", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_TOOLTIP_SERVICEUNAVAILABLE", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_TOOLTIP_UNAVAILABLE", 
    "SHOWCASESTYLEBUYING_BOUGHTMSG", 
    "SHOWCASESTYLEBUYING_NOVEHICLEMSG", 
    "SHOWCASESTYLEBUYING_OUTOFTIMEMSG", 
    "SHOWCASESTYLEBUYING_TIMEREMAINING_DESC", 
    "TOPPANEL_TAB_BASEVEHICLE_VEHICLE", 
    "TOPPANEL_TAB_PERSONALNUMBERVEHICLE_STYLE", 
    "TOPPANEL_TAB_STYLE", 
    "TOPPANEL_TAB_VEHICLE", 
    "getBackBtnLabel", 
    "getOfferLabel", 
    "getOfferName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VEHICLE_PREVIEW.getBackBtnLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VEHICLE_PREVIEW"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VEHICLE_PREVIEW.getOfferLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VEHICLE_PREVIEW"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VEHICLE_PREVIEW.getOfferName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VEHICLE_PREVIEW"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VEHICLE_PREVIEW_SOUND_SPACE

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
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VEHPREVIEW_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "BATTLE_BONUS", 
    "BOTTOM_PANEL_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_PY_ALIAS", 
    "BOTTOM_PANEL_PY_ALIAS", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_LINKAGE", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_PY_ALIAS", 
    "BOTTOM_PANEL_TRADE_IN_LINKAGE", 
    "BOTTOM_PANEL_TRADE_IN_PY_ALIAS", 
    "BOTTOM_PANEL_WELL", 
    "BOTTOM_PANEL_WELL_PY_ALIAS", 
    "BOTTOM_PANEL_WOT_PLUS_LINKAGE", 
    "BROWSE_LINKAGE", 
    "COLLECTIBLE", 
    "COLLECTIBLE_WITHOUT_MODULES", 
    "CREDIT_BONUS", 
    "CREW_BONUS", 
    "CREW_INFO_DATA_CLASS_NAME", 
    "CREW_INFO_LINKAGE", 
    "CREW_TAB_INJECT", 
    "ELITE_FACT_SHEET_DATA_CLASS_NAME", 
    "ELITE_FACT_SHEET_LINKAGE", 
    "FACT_SHEET_DATA_CLASS_NAME", 
    "FACT_SHEET_LINKAGE", 
    "MODULES_LINKAGE", 
    "MODULES_PY_ALIAS", 
    "PARAMETERS_PY_ALIAS", 
    "REGULAR", 
    "REPLACE_BONUS", 
    "TOP_PANEL_TABS_LINKAGE", 
    "TOP_PANEL_TABS_PY_ALIAS", 
    "TRADE_OFF_WIDGET_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VEH_COMPARE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 192, 
  "attribute_names": [
    "ADDVEHPOPOVER_BTNADD", 
    "ADDVEHPOPOVER_BTNCANCEL", 
    "ADDVEHPOPOVER_HEADER", 
    "ADDVEHPOPOVER_SHOWONLYMYVAHICLES", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPARE", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPAREDISABLED", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPAREDISABLED_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPAREDISABLED_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_INHANGAR", 
    "ADDVEHPOPOVER_TOOLTIPS_INHANGAR_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_INHANGAR_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_LEVEL", 
    "ADDVEHPOPOVER_TOOLTIPS_LEVEL_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_LEVEL_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_NATION", 
    "ADDVEHPOPOVER_TOOLTIPS_NATION_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_NATION_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_SELECTVEHICLE", 
    "ADDVEHPOPOVER_TOOLTIPS_SELECTVEHICLE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_SELECTVEHICLE_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_TITLE", 
    "ADDVEHPOPOVER_TOOLTIPS_TITLE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_TITLE_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_TYPE", 
    "ADDVEHPOPOVER_TOOLTIPS_TYPE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_TYPE_HEADER", 
    "ADDVEHPOPOVER_VEHICLENAME", 
    "CARTPOPOVER_CONFIGURATIONTYPE_BASIC", 
    "CARTPOPOVER_CONFIGURATIONTYPE_CURRENT", 
    "CARTPOPOVER_CONFIGURATIONTYPE_CUSTOM", 
    "CARTPOPOVER_CONFIGURATIONTYPE_ENUM", 
    "CARTPOPOVER_CONFIGURATIONTYPE_PREMIUM", 
    "CARTPOPOVER_FULLBASKETCMPBTN_TOOLTIP", 
    "CARTPOPOVER_FULLBASKETCMPBTN_TOOLTIP_ATTENTION", 
    "CARTPOPOVER_FULLBASKETCMPBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_GOTOCOMPAREBTN_LABEL", 
    "CARTPOPOVER_OPENCMPBTN_TOOLTIP", 
    "CARTPOPOVER_OPENCMPBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_OPENCMPBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVEALLBTN_LABEL", 
    "CARTPOPOVER_REMOVEALLBTN_TOOLTIP", 
    "CARTPOPOVER_REMOVEALLBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVEALLBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVEBTNLOCKED_TOOLTIP", 
    "CARTPOPOVER_REMOVEBTNLOCKED_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVEBTNLOCKED_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVEBTN_TOOLTIP", 
    "CARTPOPOVER_REMOVEBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVEBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVELOCKEDBTN_TOOLTIP", 
    "CARTPOPOVER_REMOVELOCKEDBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVELOCKEDBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_SORTING_NATION", 
    "CARTPOPOVER_SORTING_NATION_BODY", 
    "CARTPOPOVER_SORTING_NATION_HEADER", 
    "CARTPOPOVER_SORTING_VEHLVL", 
    "CARTPOPOVER_SORTING_VEHLVL_BODY", 
    "CARTPOPOVER_SORTING_VEHLVL_HEADER", 
    "CARTPOPOVER_SORTING_VEHNAME", 
    "CARTPOPOVER_SORTING_VEHNAME_TOOLTIP", 
    "CARTPOPOVER_SORTING_VEHNAME_TOOLTIP_BODY", 
    "CARTPOPOVER_SORTING_VEHNAME_TOOLTIP_HEADER", 
    "CARTPOPOVER_SORTING_VEHTYPE", 
    "CARTPOPOVER_SORTING_VEHTYPE_BODY", 
    "CARTPOPOVER_SORTING_VEHTYPE_HEADER", 
    "CARTPOPOVER_TITLE", 
    "COMPAREVEHICLEBTN_TOOLTIPS_DISABLEDONSERVER_ATTENTION", 
    "HEADER_CLOSEBTN_LABEL", 
    "MENU_CLONEFORCOMPARE", 
    "MODULESVIEW_CLOSEBTNLABEL", 
    "MODULESVIEW_CLOSEBTNLABEL_TOOLTIP", 
    "MODULESVIEW_CLOSEBTNLABEL_TOOLTIP_BODY", 
    "MODULESVIEW_CLOSEBTNLABEL_TOOLTIP_HEADER", 
    "MODULESVIEW_COMPAREBTNLABEL", 
    "MODULESVIEW_COMPAREBTNLABEL_TOOLTIP", 
    "MODULESVIEW_COMPAREBTNLABEL_TOOLTIP_BODY", 
    "MODULESVIEW_COMPAREBTNLABEL_TOOLTIP_HEADER", 
    "MODULESVIEW_RESETBTNLABEL", 
    "MODULESVIEW_RESETBTNLABEL_TOOLTIP", 
    "MODULESVIEW_RESETBTNLABEL_TOOLTIP_BODY", 
    "MODULESVIEW_RESETBTNLABEL_TOOLTIP_HEADER", 
    "MODULESVIEW_TITLE", 
    "MODULESVIEW_VEHICLESTATUS_INHANGAR", 
    "MODULESVIEW_VEHICLESTATUS_READYTOBUY", 
    "MODULESVIEW_VEHICLESTATUS_READYTORESEARCH", 
    "SKILLSCONF_EMPTY", 
    "SKILLSCONF_EMPTYTOOLTIP_BODY", 
    "SKILLSCONF_EMPTYTOOLTIP_HEADER", 
    "SKILLSCONF_HEADER", 
    "SKILLSELECT_BONUSSKILLS", 
    "SKILLSELECT_BUTTON_ADDTOCOMPARE", 
    "SKILLSELECT_BUTTON_CANCEL", 
    "SKILLSELECT_BUTTON_RESTORE", 
    "SKILLSELECT_MAJORSKILLS", 
    "SKILLSELECT_TOOLTIPHINT", 
    "SKILLSELECT_TOOLTIP_ADDITIONALROLES", 
    "SKILLSELECT_TOOLTIP_GENERALPRINCIPLE", 
    "SKILLSELECT_TOOLTIP_GENERALPRINCIPLEDESCRIPTION", 
    "SKILLSELECT_TOOLTIP_HEADING", 
    "SKILLSELECT_TOOLTIP_ROLES", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE_BODY", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE_HEADER", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED_BODY", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED_HEADER", 
    "TECHTREE_TOOLTIPS_ADDTOCOMPARE", 
    "TECHTREE_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "TECHTREE_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "VEHCONF_APPLYBTNLABEL", 
    "VEHCONF_BTNCLEANUP", 
    "VEHCONF_CANCELBTNLABEL", 
    "VEHCONF_CANCELBTNLABEL_TOOLTIP", 
    "VEHCONF_CANCELBTNLABEL_TOOLTIP_BODY", 
    "VEHCONF_CANCELBTNLABEL_TOOLTIP_HEADER", 
    "VEHCONF_COMPAREBTNLABEL_TOOLTIP", 
    "VEHCONF_COMPAREBTNLABEL_TOOLTIP_BODY", 
    "VEHCONF_COMPAREBTNLABEL_TOOLTIP_HEADER", 
    "VEHCONF_CONFAVAILABLE", 
    "VEHCONF_DOESNTAFFECT", 
    "VEHCONF_EQUIPMENT", 
    "VEHCONF_HEADER", 
    "VEHCONF_MODIFICATIONS_CHOOSE", 
    "VEHCONF_MODIFICATIONS_TITLE", 
    "VEHCONF_MODULES", 
    "VEHCONF_RESETBTNLABEL", 
    "VEHCONF_RESETBTNLABEL_TOOLTIP", 
    "VEHCONF_RESETBTNLABEL_TOOLTIP_BODY", 
    "VEHCONF_RESETBTNLABEL_TOOLTIP_HEADER", 
    "VEHCONF_TOOLTIPS_BTNCLEANUP", 
    "VEHCONF_TOOLTIPS_BTNCLEANUP_BODY", 
    "VEHCONF_TOOLTIPS_BTNCLEANUP_HEADER", 
    "VEHCONF_TOOLTIPS_CAMOINFO", 
    "VEHCONF_TOOLTIPS_CAMOINFODISABLED_BODY", 
    "VEHCONF_TOOLTIPS_CAMOINFODISABLED_HEADER", 
    "VEHCONF_TOOLTIPS_CAMOTITLE", 
    "VEHCONF_TOOLTIPS_DEFCAMOINFO", 
    "VEHCONF_TOOLTIPS_DEVICENOTAFFECTEDTTC", 
    "VEHCONF_TOOLTIPS_MODIFICATIONS_DESCRIPTION", 
    "VEHCONF_TOOLTIPS_MODIFICATIONS_REMOVE", 
    "VEHCONF_TOOLTIPS_MODIFICATIONS_TITLE", 
    "VEHCONF_TOOLTIPS_REVERTBTN_BODY", 
    "VEHCONF_TOOLTIPS_REVERTBTN_HEADER", 
    "VEHCONF_TOOLTIPS_TOPMODULESLABEL_BODY", 
    "VEHCONF_TOOLTIPS_TOPMODULESLABEL_HEADER", 
    "VEHCONF_TOOLTIPS_TOPMODULESOFF_BODY", 
    "VEHCONF_TOOLTIPS_TOPMODULESOFF_HEADER", 
    "VEHCONF_TOOLTIPS_TOPMODULESON_BODY", 
    "VEHCONF_TOOLTIPS_TOPMODULESON_HEADER", 
    "VEHCONF_TOPMODULESBTNLABEL", 
    "VEHCONF_TOPMODULESLABEL", 
    "VEHICLECOMPAREVIEW_BTNADDVEHICLES", 
    "VEHICLECOMPAREVIEW_CONFIGURATIONTYPE_BASIC", 
    "VEHICLECOMPAREVIEW_CONFIGURATIONTYPE_CURRENT", 
    "VEHICLECOMPAREVIEW_CONFIGURATIONTYPE_CUSTOM", 
    "VEHICLECOMPAREVIEW_CONFIGURE", 
    "VEHICLECOMPAREVIEW_TOHANGAR", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_ADDVEHICLES_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_ADDVEHICLES_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_CONFIGURE_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_CONFIGURE_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEALLVEHICLES_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEALLVEHICLES_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEFROMCOMPARE_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEFROMCOMPARE_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOHANGAR_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOHANGAR_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOPREVIEW_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOPREVIEW_HEADER", 
    "VEHICLECOMPAREVIEW_TOPPANEL_NOVEHICLE", 
    "VEHICLECOMPAREVIEW_TOPPANEL_PREMIUM", 
    "VEHICLECOMPAREVIEW_TOPPANEL_VEHICLESCOUNT", 
    "VEHICLECOMPAREVIEW_TOPREVIEW", 
    "VEHPREVIEW_COMPAREINFO_ADDTOCOMPARE", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE_BODY", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE_HEADER", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED_BODY", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED_HEADER", 
    "cartpopover_configurationtype"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VEH_COMPARE.cartpopover_configurationtype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VEH_COMPARE"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_VehiclePreview__comparisonBasket", 
    "_VehiclePreview__fullUpdate", 
    "_VehiclePreview__getInfoPanelListDescription", 
    "_VehiclePreview__guiLoader", 
    "_VehiclePreview__handleWindowClose", 
    "_VehiclePreview__heroTanksControl", 
    "_VehiclePreview__onCompareBasketChanged", 
    "_VehiclePreview__onHangarCreateOrRefresh", 
    "_VehiclePreview__onOfferChanged", 
    "_VehiclePreview__onVehicleChanged", 
    "_VehiclePreview__onVehicleLoading", 
    "_VehiclePreview__onViewLoaded", 
    "_VehiclePreview__prepareItems", 
    "_VehiclePreview__settingsCore", 
    "_VehiclePreview__updateCrewTabLabel", 
    "_VehiclePreview__updateHeaderData", 
    "_VehiclePreview__updateModuleBullet", 
    "_VehiclePreview__updateTabsData", 
    "_createSelectableLogic", 
    "_dispose", 
    "_fade3DEntityAndHideTT", 
    "_getData", 
    "_getPrbEntityType", 
    "_hangarSpace", 
    "_highlight3DEntityAndShowTT", 
    "_itemsCache", 
    "_onInventoryChanged", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "_processBackClick", 
    "_resetPostProgressionBullet", 
    "closeView", 
    "handleSelectedEntityUpdated", 
    "onBackClick", 
    "onCompareClick", 
    "onGoToPostProgressionClick", 
    "onOpenInfoTab", 
    "setBottomPanel", 
    "setTopPanel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView", 
    "gui.Scaleform.daapi.view.meta.VehiclePreviewMeta.VehiclePreviewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__fullUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__getInfoPanelListDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__handleWindowClose

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onCompareBasketChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onHangarCreateOrRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onOfferChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onVehicleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctxEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__prepareItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateCrewTabLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateModuleBullet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateTabsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._createSelectableLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._fade3DEntityAndHideTT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._highlight3DEntityAndShowTT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._onInventoryChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._processBackClick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._resetPostProgressionBullet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.handleSelectedEntityUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onBackClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onCompareClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onGoToPostProgressionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onOpenInfoTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.setBottomPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.setTopPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ViewEventType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DESTROY_GUI_IMPL_VIEW", 
    "DESTROY_VIEW", 
    "LOAD_GUI_IMPL_VIEW", 
    "LOAD_VIEW", 
    "LOAD_VIEWS_CHAIN", 
    "PRELOAD_VIEW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview._getModulesTabIdx

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview._updateCollectorHintParameters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview._updatePostProgressionParameters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.addBuiltInEquipment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (packItems, itemsCache, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.getHeroTankPreviewParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.getTutorialGlobalStorage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **INHERITS** -> gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehiclePreviewMeta.VehiclePreviewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onCompareBasketChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._onInventoryChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._highlight3DEntityAndShowTT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._processBackClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._createSelectableLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateCrewTabLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onVehicleLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__fullUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onCompareClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateModuleBullet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._fade3DEntityAndHideTT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onGoToPostProgressionClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.handleSelectedEntityUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__handleWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__getInfoPanelListDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._getPrbEntityType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onOfferChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._resetPostProgressionBullet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateTabsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._getData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.setBottomPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onBackClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onHangarCreateOrRefresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onOpenInfoTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.setTopPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__prepareItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.CameraMovementStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.PERSONAL_MISSIONS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VEHPREVIEW_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackTypeGroup - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **INHERITS** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.onMouseClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.recreateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._onVehicleDestroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.removeModelFromScene (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._HeroTank__isInPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._updateInteractive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.onEnterWorld (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._updateHeroTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.onLeaveWorld (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._HeroTank__updateHeroTankVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._onVehicleLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._createAppearance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._HeroTank__getVehicleDescriptorByIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry.description (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry.extra (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry.id (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry.count (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry.title (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry.iconSource (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry.compensation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackEntry.groupID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ViewEventType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ItemPackType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VEH_COMPARE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VEH_COMPARE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VEH_COMPARE.cartpopover_configurationtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.PreviewSelectableLogic - **INHERITS** -> hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.PreviewSelectableLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.PreviewSelectableLogic._filterEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VEHICLE_PREVIEW - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VEHICLE_PREVIEW - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VEHICLE_PREVIEW.getBackBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VEHICLE_PREVIEW - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VEHICLE_PREVIEW.getOfferLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VEHICLE_PREVIEW - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VEHICLE_PREVIEW.getOfferName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.getCurrentFromBoxes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.getCurrentRelatedURL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.getCurrentTankStyleId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.getRandomTankCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.getCurrentShopUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.setDebugTankCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.setEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.getCurrentVehicleName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.getCurrentTankCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.setInteractive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHeroTankController.getCurrentTankCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.space (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.spaceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.spacePath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.inited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.UI_STORAGE_KEYS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.BuyVehicleWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LobbySelectableView - **INHERITS** -> gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LobbySelectableView - **INHERITS** -> hangar_selectable_objects.interfaces.ISelectableLogicCallback (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LobbySelectableView._highlight3DEntityAndShowTT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LobbySelectableView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LobbySelectableView.onHighlight3DEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LobbySelectableView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LobbySelectableView._activateSelectableLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LobbySelectableView._deactivateSelectableLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LobbySelectableView._createSelectableLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LobbySelectableView._fade3DEntityAndHideTT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LobbySelectableView.onFade3DEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.PostBattleResultsEntryState - **INHERITS** -> gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.PostBattleResultsEntryState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.PostBattleResultsEntryState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.PostBattleResultsEntryState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.PostBattleResultsEntryState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.PostBattleResultsEntryState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.PostBattleResultsEntryState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ShopCloseItemStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ShopCloseItemStates - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.ShopCloseItemStates._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview - **IMPORTS** -> itertools (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.GLOBAL_FLAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.CameraRelatedEvents - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreviewMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreviewMeta.as_setBottomPanelS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreviewMeta.onOpenInfoTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreviewMeta.onBackClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreviewMeta.as_setBulletVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreviewMeta.as_hide3DSceneTooltipS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreviewMeta.onCompareClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreviewMeta.as_setTabsDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreviewMeta.as_show3DSceneTooltipS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreviewMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreviewMeta.as_setTopPanelS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreviewMeta.onGoToPostProgressionClick (Runtime class dictionary)