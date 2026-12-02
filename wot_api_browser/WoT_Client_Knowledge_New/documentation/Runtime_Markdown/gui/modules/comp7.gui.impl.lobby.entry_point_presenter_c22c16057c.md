# comp7.gui.impl.lobby.entry_point_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.entry_point_presenter
- **Objects:** 203
- **Updated:** 2026-12-02 10:58:17

## Objects

### comp7.gui.impl.lobby.entry_point_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/entry_point_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "AccountSettings", 
    "COMP7_UI_SECTION", 
    "COMP7_UMG_PROGRESSION_POINTS_SEEN", 
    "Comp7OverlapCtrlMixin", 
    "EntryPointModel", 
    "EntryPointPresenter", 
    "IComp7Controller", 
    "IGlobalListener", 
    "ProgressionTooltip", 
    "R", 
    "SeasonName", 
    "TooltipPositionerMixin", 
    "ViewComponent", 
    "absolute_import", 
    "account_settings", 
    "comp7_model_helpers", 
    "comp7_qualification_helpers", 
    "comp7_shared", 
    "dependency", 
    "getSeasonNameEnum", 
    "showComp7MetaRootTab"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings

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

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Security and Validation

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.COMP7_UI_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.entry_point_presenter.COMP7_UMG_PROGRESSION_POINTS_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7UMGProgressionPointsSeen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.entry_point_presenter.Comp7OverlapCtrlMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_onVisibleRouteChanged"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.Comp7OverlapCtrlMixin._onVisibleRouteChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.Comp7OverlapCtrlMixin"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_initialize", 
    "divisionInfo", 
    "getCurrentScore", 
    "getDivisionInfoType", 
    "getHasRankInactivity", 
    "getIsEnabled", 
    "getIsEntryPointAnimationSeen", 
    "getPrevScore", 
    "getQualificationModelType", 
    "getRank", 
    "getRankInactivityCount", 
    "getSeasonName", 
    "getTopPercentage", 
    "onAnimationEnd", 
    "onEntryPointAnimationSeen", 
    "onOpenMeta", 
    "qualificationModel", 
    "setCurrentScore", 
    "setHasRankInactivity", 
    "setIsEnabled", 
    "setIsEntryPointAnimationSeen", 
    "setPrevScore", 
    "setRank", 
    "setRankInactivityCount", 
    "setSeasonName", 
    "setTopPercentage"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.divisionInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getCurrentScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getDivisionInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getHasRankInactivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getIsEntryPointAnimationSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getPrevScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getQualificationModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getRankInactivityCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getTopPercentage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.qualificationModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setCurrentScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setHasRankInactivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setIsEntryPointAnimationSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setPrevScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setRankInactivityCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setTopPercentage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_EntryPointPresenter__comp7Controller", 
    "_EntryPointPresenter__onAnimationEnd", 
    "_EntryPointPresenter__onEntryPointAnimationSeen", 
    "_EntryPointPresenter__onOpenMetaClick", 
    "_EntryPointPresenter__updateProgressionData", 
    "_EntryPointPresenter__updateQualificationData", 
    "_EntryPointPresenter__updateRating", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_rawUpdate", 
    "_updateViewModel", 
    "createToolTipContent", 
    "getPrevUmgProgressionPointsSeen", 
    "setUmgProgressionPointsSeen", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__onAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

**Additional Topics:** Animation, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__onEntryPointAnimationSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

**Additional Topics:** Animation, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__onOpenMetaClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__updateProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__updateQualificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__updateRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter.getPrevUmgProgressionPointsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter.setUmgProgressionPointsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (curPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Platform and System Integration

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Store and Purchases

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases, Vehicles

### comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_ProgressionTooltip__comp7Controller", 
    "_ProgressionTooltip__updateData", 
    "_ProgressionTooltip__updateProgressionData", 
    "_ProgressionTooltip__updateQualificationdata", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip._ProgressionTooltip__updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip._ProgressionTooltip__updateProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip._ProgressionTooltip__updateQualificationdata

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.entry_point_presenter.R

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

### comp7.gui.impl.lobby.entry_point_presenter.SeasonName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FIRST", 
    "SECOND", 
    "THIRD", 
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

### comp7.gui.impl.lobby.entry_point_presenter.SeasonName._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.SeasonName"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_TooltipPositionerMixin__onWindowPositionChanged", 
    "createToolTip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.getSeasonNameEnum

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.entry_point_presenter.showComp7MetaRootTab

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getPrevScore (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getHasRankInactivity (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setIsEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.qualificationModel (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setIsEntryPointAnimationSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setRankInactivityCount (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getQualificationModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getDivisionInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setHasRankInactivity (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setPrevScore (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setCurrentScore (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.divisionInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getIsEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getRank (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getCurrentScore (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getIsEntryPointAnimationSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setRank (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getRankInactivityCount (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_model_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener.startGlobalListening (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.account_settings (Runtime module namespace reference)
- comp7.gui.impl.lobby.entry_point_presenter.SeasonName - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.SeasonName - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.SeasonName._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._initChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.dependencies (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._setChild (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._registerChild (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._constructChild (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.prepare (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._getRoot (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.dependents (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._getChild (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.Comp7OverlapCtrlMixin - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.Comp7OverlapCtrlMixin - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.Comp7OverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip._ProgressionTooltip__updateProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip._ProgressionTooltip__updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip._ProgressionTooltip__updateQualificationdata (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter - **INHERITS** -> comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__updateProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter.getPrevUmgProgressionPointsSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter.setUmgProgressionPointsSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__onEntryPointAnimationSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__onOpenMetaClick (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__updateQualificationData (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__updateRating (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._rawUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._updateViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__onAnimationEnd (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.gui.impl.lobby.entry_point_presenter - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.entry_point_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setManualData (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._getValue (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setCounters (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getFavorites (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.clearCache (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getCounters (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._readSection (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._readUserSection (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.rebindKey (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.convert (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setFavorites (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getManualData (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._setValue (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.onSettingsChanging (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setSessionSettings (Runtime class dictionary)