# gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter
- **Objects:** 350
- **Updated:** 2026-12-02 11:13:45

## Objects

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "AccountSettings", 
    "AppearAnimationState", 
    "BaseBattlePassEntryPointView", 
    "BattlePassCompletedTooltipView", 
    "BattlePassInProgressTooltipView", 
    "BattlePassModel", 
    "BattlePassNoChapterTooltipView", 
    "BattlePassPresenter", 
    "BigWorld", 
    "IBattlePassController", 
    "IBattlePassService", 
    "IHangarSpace", 
    "IS_BATTLE_PASS_START_ANIMATION_SEEN", 
    "Optional", 
    "OverlapCtrlMixin", 
    "R", 
    "Set", 
    "TooltipPositionerMixin", 
    "UserMissionChildPresenter", 
    "UserMissionGroups", 
    "ViewComponent", 
    "WidgetState", 
    "_LastEntryState", 
    "_SPACE_CREATED_UPDATE_DELAY", 
    "_g_entryLastState", 
    "absolute_import", 
    "dependency", 
    "findFirst", 
    "getPresentLevel", 
    "getTimeExpirations", 
    "isExtraChapterSeen", 
    "isExtraContentResolved", 
    "isHolidayChapterSeen", 
    "isUmgExtraChapterSeen", 
    "setHolidayChapterSeen", 
    "setUmgExtraChapterSeen", 
    "showBattlePass", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Logic, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Logic, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AppearAnimationState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "PLAYED", 
    "READY", 
    "WAITING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AppearAnimationState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AppearAnimationState"
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "_BaseBattlePassEntryPointView__battlePass", 
    "_BaseBattlePassEntryPointView__itemsCache", 
    "_BaseBattlePassEntryPointView__onAwardViewClose", 
    "_BaseBattlePassEntryPointView__settingsCore", 
    "_addListeners", 
    "_getCurrentArenaBonusType", 
    "_getEvents", 
    "_getListeners", 
    "_getNotChosenRewardCount", 
    "_getQueueType", 
    "_getTooltip", 
    "_onChapterChanged", 
    "_onClick", 
    "_onOffersUpdated", 
    "_onPointsUpdated", 
    "_removeListeners", 
    "_start", 
    "_stop", 
    "_updateData", 
    "battlePassState", 
    "chapterID", 
    "currentLevel", 
    "cycle", 
    "freePoints", 
    "hasExtra", 
    "isBought", 
    "isChapterChosen", 
    "isCompleted", 
    "isHoliday", 
    "isPaused", 
    "isPostProgressionActive", 
    "level", 
    "onPrbEntitySwitched", 
    "progress", 
    "seasonNum"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener", 
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._BaseBattlePassEntryPointView__onAwardViewClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getCurrentArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

**Additional Topics:** Battle Logic

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._onChapterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._onOffersUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._onPointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.battlePassState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.chapterID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.currentLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.cycle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.freePoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.hasExtra

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isBought

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isChapterChosen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isHoliday

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isPaused

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.seasonNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattlePassCompletedTooltipView__battlePass", 
    "_BattlePassCompletedTooltipView__isAvailableTankmen", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView._BattlePassCompletedTooltipView__isAvailableTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shopPackages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_BattlePassInProgressTooltipView__battlePass", 
    "_BattlePassInProgressTooltipView__battleRoyaleController", 
    "_BattlePassInProgressTooltipView__battleType", 
    "_BattlePassInProgressTooltipView__createBattleRoyalePointsBlock", 
    "_BattlePassInProgressTooltipView__getAwards", 
    "_BattlePassInProgressTooltipView__getBattleRoyalePoints", 
    "_BattlePassInProgressTooltipView__lobbyContext", 
    "_BattlePassInProgressTooltipView__updateBattleRoyalePoints", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_customBattleTypeIcon", 
    "_hasRewardPoints", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__createBattleRoyalePointsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointsByMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, rewardsList, level, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameMode, externapPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__updateBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, availableBPTier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._customBattleTypeIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._hasRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_initialize", 
    "getAppearAnimationState", 
    "getChapterID", 
    "getHasExtraChapter", 
    "getIsBought", 
    "getIsExtraChapter", 
    "getIsExtraChapterHighlighted", 
    "getIsHoliday", 
    "getIsPaused", 
    "getLastSeenStateType", 
    "getLevelPoints", 
    "getSeason", 
    "getTimeLeft", 
    "getTooltipID", 
    "getWidgetState", 
    "lastSeenState", 
    "onIntroAnimationPlayed", 
    "onOpenBattlePass", 
    "onWidgetUnmounted", 
    "setAppearAnimationState", 
    "setChapterID", 
    "setHasExtraChapter", 
    "setIsBought", 
    "setIsExtraChapter", 
    "setIsExtraChapterHighlighted", 
    "setIsHoliday", 
    "setIsPaused", 
    "setLevelPoints", 
    "setSeason", 
    "setTimeLeft", 
    "setTooltipID", 
    "setWidgetState"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.widget.base_battle_pass_model.BaseBattlePassModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getAppearAnimationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Animation, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getHasExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getIsBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getIsExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getIsExtraChapterHighlighted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getIsHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getIsPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getLastSeenStateType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getTooltipID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getWidgetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.lastSeenState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setAppearAnimationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Animation, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setHasExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setIsBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setIsExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setIsExtraChapterHighlighted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setIsHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setIsPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setTooltipID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setWidgetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassNoChapterTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BattlePassNoChapterTooltipView__battlePassController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassNoChapterTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassNoChapterTooltipView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassNoChapterTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassNoChapterTooltipView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "GROUP", 
    "_BattlePassPresenter__battlePass", 
    "_BattlePassPresenter__hangarSpace", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createInProgressTooltipView", 
    "_delayedUpdateAfterSpaceCreated", 
    "_fillLastSeen", 
    "_fillModel", 
    "_fillViewModel", 
    "_finalize", 
    "_getAppearAnimationState", 
    "_getEvents", 
    "_getTimeLeft", 
    "_getUncompletedExtraChapterID", 
    "_getWidgetState", 
    "_hasExtraChapter", 
    "_isIntroAnimationPlayed", 
    "_needToRemindExtraChapter", 
    "_needToShowExtraIntro", 
    "_onBattlePassChanged", 
    "_onClick", 
    "_onIntroAnimationPlayed", 
    "_onLoading", 
    "_onOffersUpdated", 
    "_onPointsUpdated", 
    "_onSpaceCreate", 
    "_onWidgetUnmounted", 
    "_preInitModel", 
    "_rawUpdate", 
    "_savePresenterLastState", 
    "_updateData", 
    "_updateOptional", 
    "_updateViewModel", 
    "battlePassService", 
    "createToolTipContent", 
    "hasDeferModelUpdate", 
    "isVisible", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._createInProgressTooltipView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._delayedUpdateAfterSpaceCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._fillLastSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx, chapterID, points, level, rewards, rewardsHash)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx, chapterID, points, limit, level, rewardsHash)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._getAppearAnimationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, widgetState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._getUncompletedExtraChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._getWidgetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBattlePassExtraChapterSeen, isBattlePassHolidayChapterSeen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._hasExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._isIntroAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._needToRemindExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._needToShowExtraIntro

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBattlePassExtraChapterSeen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onBattlePassChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onIntroAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onOffersUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onPointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onSpaceCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onWidgetUnmounted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._preInitModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._savePresenterLastState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._updateOptional

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter.hasDeferModelUpdate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "finalize", 
    "isVisible", 
    "onBattlePassChanged", 
    "startListening", 
    "stopListening"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Vehicle Customization

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Camera and View, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IS_BATTLE_PASS_START_ANIMATION_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isBattlePassStartAnimationSeen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_MIN_WINDOW_HEIGHT", 
    "_MIN_WINDOW_WIDTH", 
    "_OverlapCtrlMixin__ACTIVE_WINDOW_STATUSES", 
    "_OverlapCtrlMixin__RESTRICTED_LAYERS", 
    "_OverlapCtrlMixin__overlayCtrl", 
    "_finalize", 
    "_getEvents", 
    "_hangarSpace", 
    "_onOverlayStateChanged", 
    "_onSpaceCreate", 
    "_onVisibleRouteChanged", 
    "_onWindowStatusChanged", 
    "_rawUpdate", 
    "_updateAll", 
    "_updateViewModelIfNeeded", 
    "_updateWindowOverlapped", 
    "deferUpdate", 
    "hasDeferModelUpdate", 
    "initOverlapCtrl", 
    "isUpdateQueued", 
    "onWidgetUnmounted", 
    "queueUpdate", 
    "readyForAnimations"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._onOverlayStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._onSpaceCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._onVisibleRouteChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._updateAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._updateViewModelIfNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._updateWindowOverlapped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.deferUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updMethod, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.hasDeferModelUpdate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.initOverlapCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.isUpdateQueued

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Matchmaker and Matchmaking

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.onWidgetUnmounted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.queueUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Matchmaker and Matchmaking

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.readyForAnimations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.Set

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.Set._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.Set"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.TooltipPositionerMixin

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.TooltipPositionerMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.TooltipPositionerMixin.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.TooltipPositionerMixin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionChildPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "GROUP", 
    "_notifyVisibilityChanged", 
    "_widgetService", 
    "isVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionChildPresenter._notifyVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionChildPresenter"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionChildPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionChildPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionGroups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_PASS", 
    "EVENTS", 
    "MISSIONS", 
    "PERSONAL_MISSIONS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent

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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.WidgetState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "COMPLETED", 
    "INTRO", 
    "PROGRESSION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.WidgetState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.WidgetState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getRewardsHash", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState.getRewardsHash

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentRewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._SPACE_CREATED_UPDATE_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._g_entryLastState

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "chapterID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "rewards", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "pointsEarned", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "rewardsHash", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.getTimeExpirations

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.isExtraChapterSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.isHolidayChapterSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.isUmgExtraChapterSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.setHolidayChapterSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.setUmgExtraChapterSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.showBattlePass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView._BattlePassCompletedTooltipView__isAvailableTankmen (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AppearAnimationState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AppearAnimationState - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AppearAnimationState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter - **EXPOSES_RUNTIME_INSTANCE** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.readyForAnimations (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.onWidgetUnmounted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._updateAll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._updateWindowOverlapped (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._onSpaceCreate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.initOverlapCtrl (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.deferUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._updateViewModelIfNeeded (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._rawUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.queueUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.hasDeferModelUpdate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._onOverlayStateChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.isUpdateQueued (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState.getRewardsHash (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionGroups - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.TooltipPositionerMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.TooltipPositionerMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.TooltipPositionerMixin.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.TooltipPositionerMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionChildPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionChildPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionChildPresenter.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionChildPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionChildPresenter._notifyVisibilityChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.base_battle_pass_model.BaseBattlePassModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getIsExtraChapterHighlighted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getIsExtraChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getWidgetState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setIsBought (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getIsPaused (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setIsPaused (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getTooltipID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setIsExtraChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setSeason (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getIsBought (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setHasExtraChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getAppearAnimationState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setIsExtraChapterHighlighted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setAppearAnimationState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getHasExtraChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getLastSeenStateType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setWidgetState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getSeason (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getIsHoliday (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.lastSeenState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setIsHoliday (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setLevelPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setTooltipID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.WidgetState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.WidgetState - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.WidgetState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.Set - **INHERITS** -> __builtin__.set (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.Set - **INHERITS** -> typing.MutableSet (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.Set - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.Set._gorg (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassNoChapterTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassNoChapterTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassNoChapterTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassNoChapterTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassNoChapterTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **INHERITS** -> gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._hasExtraChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onBattlePassChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._rawUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onSpaceCreate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._preInitModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._savePresenterLastState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._needToShowExtraIntro (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._createInProgressTooltipView (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onIntroAnimationPlayed (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._updateOptional (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._fillLastSeen (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onOffersUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._getWidgetState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._getUncompletedExtraChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onPointsUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._getTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._getAppearAnimationState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._isIntroAnimationPlayed (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onWidgetUnmounted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter.hasDeferModelUpdate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._updateData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._delayedUpdateAfterSpaceCreated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._fillModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._needToRemindExtraChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getListeners (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.battlePassState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._onChapterChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.hasExtra (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isChapterChosen (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._onClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._start (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._onOffersUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getQueueType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.seasonNum (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isPostProgressionActive (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.progress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._BaseBattlePassEntryPointView__onAwardViewClose (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.cycle (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isCompleted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.currentLevel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isHoliday (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._addListeners (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.freePoints (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getTooltip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.level (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isBought (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._onPointsUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isPaused (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._updateData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.chapterID (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getCurrentArenaBonusType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._hasRewardPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._customBattleTypeIcon (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__createBattleRoyalePointsBlock (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getAwards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__updateBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter - **IMPORTS** -> BigWorld (Runtime module namespace reference)