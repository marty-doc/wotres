# last_stand.gui.impl.lobby.hangar_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.hangar_view
- **Objects:** 350
- **Updated:** 2026-12-02 11:20:53

## Objects

### last_stand.gui.impl.lobby.hangar_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "AccountStyles", 
    "BattleResultView", 
    "DifficultyView", 
    "ExtendedTextTooltip", 
    "HANGAR_KEY_BINDINGS", 
    "HANGAR_SOUND_SETTINGS", 
    "HANGAR_VIEW_SETTINGS", 
    "HangarSettingsModel", 
    "HangarView", 
    "HangarViewModel", 
    "HangarWindow", 
    "IDifficultyLevelController", 
    "IGuiLoader", 
    "IHangarSpace", 
    "ILSController", 
    "INotificationWindowController", 
    "IRoutableView", 
    "ISettingsCore", 
    "KeyBindingsModel", 
    "LSBattleCarouselFilter", 
    "LSCrewPresenter", 
    "LSVehicleInventoryPresenter", 
    "LSVehicleParamsPresenter", 
    "LSVehiclesDailyPresenter", 
    "LSVehiclesFilterComponent", 
    "LSVehiclesStatisticsPresenter", 
    "LastStandLoadoutPresenter", 
    "LootboxEntryPointPresenter", 
    "MainMenuPresenter", 
    "OptionalDevicesAssistantPresenter", 
    "ParallaxView", 
    "R", 
    "SettingsPresenter", 
    "SubstateRouter", 
    "SwitcherPresenter", 
    "VehicleFiltersDataProvider", 
    "VehicleMenuPresenter", 
    "VehiclePlaylistsPresenter", 
    "VehiclesInfoPresenter", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowStatus", 
    "_logger", 
    "absolute_import", 
    "app_getter", 
    "dependency", 
    "events", 
    "g_clientUpdateManager", 
    "g_currentPreviewVehicle", 
    "g_eventBus", 
    "getLobbyStateMachine", 
    "getSharedMenuItems", 
    "logging", 
    "showInfoPage", 
    "showLobbyMenu", 
    "showNarrationWindowView", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.AccountStyles

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_AccountStyles__onCacheResync", 
    "_AccountStyles__updateCriteria", 
    "_customizationService", 
    "_itemsCache", 
    "criteria", 
    "destroy", 
    "initialize", 
    "recalculate", 
    "vehiclesWith3DStyles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.AccountStyles._AccountStyles__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.AccountStyles"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.AccountStyles._AccountStyles__updateCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.AccountStyles"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.AccountStyles.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.AccountStyles"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.AccountStyles.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.AccountStyles"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.AccountStyles.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.AccountStyles"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.AccountStyles.recalculate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.AccountStyles"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.AccountStyles.vehiclesWith3DStyles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.AccountStyles"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.BattleResultView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_BattleResultView__arenaUniqueID", 
    "_BattleResultView__bonusCache", 
    "_BattleResultView__checkLootBox", 
    "_BattleResultView__fillCommonInfo", 
    "_BattleResultView__fillPlayerInfo", 
    "_BattleResultView__fillRewardsInfo", 
    "_BattleResultView__fillViewModel", 
    "_BattleResultView__filterBonuses", 
    "_BattleResultView__geProgressPointsCountFromTokens", 
    "_BattleResultView__getCreditsBonus", 
    "_BattleResultView__getDailyProgressPoints", 
    "_BattleResultView__getLeaderboardPosition", 
    "_BattleResultView__getPersonalVO", 
    "_BattleResultView__getProgressPointsBonus", 
    "_BattleResultView__getQuestBonuses", 
    "_BattleResultView__idGen", 
    "_BattleResultView__playVoiceover", 
    "_BattleResultView__tooltipCtx", 
    "_MAX_BONUSES_IN_VIEW", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "_subscribe", 
    "_unsubscribe", 
    "battleResults", 
    "createContextMenu", 
    "createToolTip", 
    "createToolTipContent", 
    "eventBattlesController", 
    "itemsCache", 
    "lobbyContext", 
    "lsArtifactsCtrl", 
    "lsCtrl", 
    "lsDifficultyMissionsCtrl", 
    "questsCache", 
    "settingsCore", 
    "viewModel"
  ], 
  "bases": [
    "last_stand.gui.impl.lobby.base_view.BaseView"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__checkLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__fillCommonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, totalVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__fillPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerInfo, totalVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__fillRewardsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, totalVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Progression and Economy

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__filterBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__geProgressPointsCountFromTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getCreditsBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, credits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Progression and Economy

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getDailyProgressPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getLeaderboardPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, players, personal, field)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getPersonalVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getProgressPointsBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getQuestBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__playVoiceover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.BattleResultView._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.BattleResultView.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Localization and Text

### last_stand.gui.impl.lobby.hangar_view.BattleResultView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.BattleResultView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.BattleResultView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.BattleResultView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HANGAR_KEY_BINDINGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hangarKeyBindings

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HANGAR_SOUND_SETTINGS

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

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### last_stand.gui.impl.lobby.hangar_view.HANGAR_VIEW_SETTINGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hangarView

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "allVehicles", 
    "getAllVehiclesType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel.allVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel.getAllVehiclesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### last_stand.gui.impl.lobby.hangar_view.HangarView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_COMMON_SOUND_SPACE", 
    "_HangarView__app", 
    "_HangarView__escapeHandler", 
    "_HangarView__fillCore", 
    "_HangarView__onAboutClick", 
    "_HangarView__onNarrationClick", 
    "_HangarView__onSettingsUpdated", 
    "_HangarView__onViewLoaded", 
    "_HangarView__setBackground", 
    "_HangarView__windowStatusChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_difficultyController", 
    "_finalize", 
    "_getChildComponents", 
    "_getEvents", 
    "_guiLoader", 
    "_hangarSpace", 
    "_initializeRouter", 
    "_notificationMgr", 
    "_onClose", 
    "_onLoaded", 
    "_onLoading", 
    "_settingsCore", 
    "_subscribe", 
    "_unsubscribe", 
    "createToolTipContent", 
    "getRouterModel", 
    "lsCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__escapeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__fillCore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__onAboutClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__onNarrationClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__onSettingsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__setBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__windowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView"
}

### last_stand.gui.impl.lobby.hangar_view.HangarView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HangarView._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView"
}

### last_stand.gui.impl.lobby.hangar_view.HangarView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HangarView._initializeRouter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HangarView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HangarView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HangarView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HangarView._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HangarView._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HangarView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HangarView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HangarView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HangarViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "getIsInfoEnabled", 
    "getIsLoadedSetup", 
    "getIsLootBoxEntryPointEnabled", 
    "getSelectedStory", 
    "getShowDailyAnim", 
    "onAboutClick", 
    "onNarrationClick", 
    "onViewLoaded", 
    "setIsInfoEnabled", 
    "setIsLoadedSetup", 
    "setIsLootBoxEntryPointEnabled", 
    "setSelectedStory", 
    "setShowDailyAnim"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.router_model.RouterModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HangarViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HangarViewModel.getShowDailyAnim

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HangarViewModel.setIsLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.HangarViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.HangarWindow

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

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage, Python API and Object Model

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### last_stand.gui.impl.lobby.hangar_view.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### last_stand.gui.impl.lobby.hangar_view.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Progression and Economy

### last_stand.gui.impl.lobby.hangar_view.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController"
}

### last_stand.gui.impl.lobby.hangar_view.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "activeQueueLength", 
    "append", 
    "clear", 
    "hasLock", 
    "hasWindow", 
    "isEnabled", 
    "isExecuting", 
    "lock", 
    "postponeActive", 
    "postponedCount", 
    "releasePostponed", 
    "unlock"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.activeQueueLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController"
}

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController"
}

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController"
}

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.hasLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController"
}

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.hasWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController"
}

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController"
}

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.isExecuting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController"
}

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController"
}

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.postponeActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController"
}

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.postponedCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController"
}

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.releasePostponed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController"
}

### last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.INotificationWindowController"
}

### last_stand.gui.impl.lobby.hangar_view.IRoutableView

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.IRoutableView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.IRoutableView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.LSBattleCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_LSBattleCarouselFilter__lsController", 
    "load", 
    "save"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CarouselFilter"
  ]
}

**Additional Topics:** Hangar and Garage, Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_view.LSBattleCarouselFilter.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSBattleCarouselFilter"
}

**Additional Topics:** Hangar and Garage, Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_view.LSBattleCarouselFilter.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSBattleCarouselFilter"
}

**Additional Topics:** Hangar and Garage, Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_view.LSCrewPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createTankmanModel"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LSCrewPresenter._createTankmanModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman, battleBoosterBonus, isQuickTrainingEnabled, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSCrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_LSVehicleInventoryPresenter__battlePass", 
    "_LSVehicleInventoryPresenter__getCurrentArenaBonusType", 
    "_LSVehicleInventoryPresenter__getTelecomRentStatus", 
    "_LSVehicleInventoryPresenter__isTelecomRentalsEnabled", 
    "_LSVehicleInventoryPresenter__lobbyContext", 
    "_LSVehicleInventoryPresenter__onBattlePassSettingsChanged", 
    "_LSVehicleInventoryPresenter__onBuySlot", 
    "_LSVehicleInventoryPresenter__onCacheResync", 
    "_LSVehicleInventoryPresenter__onGoBuyVehicle", 
    "_LSVehicleInventoryPresenter__onGoRecoverVehicle", 
    "_LSVehicleInventoryPresenter__onSelectVehicle", 
    "_LSVehicleInventoryPresenter__onTelecomPendingRentChanged", 
    "_LSVehicleInventoryPresenter__onTokensUpdated", 
    "_LSVehicleInventoryPresenter__onVehicleChanged", 
    "_LSVehicleInventoryPresenter__prbEntity", 
    "_LSVehicleInventoryPresenter__updateModel", 
    "_LSVehicleInventoryPresenter__updateSelectedModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_getIsBpEntityValid", 
    "_itemsCache", 
    "_lsCtrl", 
    "_lsVehicleCtrl", 
    "_onLoading", 
    "createToolTipContent", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__getCurrentArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__getTelecomRentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__isTelecomRentalsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onBattlePassSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onBuySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onGoBuyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onGoRecoverVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onSelectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onTelecomPendingRentChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onTokensUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__updateSelectedModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._getIsBpEntityValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_LSVehicleParamsPresenter__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getDefaultVehicle", 
    "_getVehicle", 
    "_removeConsumables"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.hangar_vehicle_params_presenter.HangarVehicleParamsPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter._getDefaultVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter._getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter._removeConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_LSVehiclesFilterComponent__createVehiclesDict", 
    "_LSVehiclesFilterComponent__onCacheResync", 
    "_itemsCache", 
    "_lsCtrl", 
    "criteria", 
    "destroy", 
    "initialize", 
    "vehicles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
  ]
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent._LSVehiclesFilterComponent__createVehiclesDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent"
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent._LSVehiclesFilterComponent__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent"
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent"
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent"
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent"
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent"
}

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_LSVehiclesStatisticsPresenter__battlePass", 
    "_LSVehiclesStatisticsPresenter__convertToStatisticsModel", 
    "_LSVehiclesStatisticsPresenter__fillVehicles", 
    "_LSVehiclesStatisticsPresenter__getVehicleStatus", 
    "_LSVehiclesStatisticsPresenter__itemsCache", 
    "_LSVehiclesStatisticsPresenter__onBPVehiclesPointsUpdated", 
    "_LSVehiclesStatisticsPresenter__onPlatoonMembersUpdate", 
    "_LSVehiclesStatisticsPresenter__onUpdateVehicles", 
    "_LSVehiclesStatisticsPresenter__onVehicleClientStateChanged", 
    "_LSVehiclesStatisticsPresenter__platoonCtrl", 
    "_LSVehiclesStatisticsPresenter__rentalsCtrl", 
    "_LSVehiclesStatisticsPresenter__updateVehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getDailyXPFactor", 
    "_getEvents", 
    "_getMaxBpScore", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__convertToStatisticsModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, accountRandomStats, prestigeLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__fillVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__getVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__onBPVehiclesPointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__onPlatoonMembersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__onUpdateVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__onVehicleClientStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__updateVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._getDailyXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._getMaxBpScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_STATES_OBSERVER", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionGroupsController", 
    "_getChildComponents", 
    "createToolTip"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter._STATES_OBSERVER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter._VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter._createAmmunitionGroupsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter"
}

### last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_LootboxEntryPointPresenter__fillEventInfo", 
    "_LootboxEntryPointPresenter__getEnabled", 
    "_LootboxEntryPointPresenter__getEventExpireTime", 
    "_LootboxEntryPointPresenter__itemsCache", 
    "_LootboxEntryPointPresenter__lobbyContext", 
    "_LootboxEntryPointPresenter__lootBoxes", 
    "_LootboxEntryPointPresenter__onAvailabilityChanged", 
    "_LootboxEntryPointPresenter__onBoxesCountChanged", 
    "_LootboxEntryPointPresenter__onLootBoxesStatusChanged", 
    "_LootboxEntryPointPresenter__onServerSettingsChanged", 
    "_LootboxEntryPointPresenter__showMain", 
    "_LootboxEntryPointPresenter__updateBoxesCount", 
    "_LootboxEntryPointPresenter__updateTime", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__fillEventInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEventExpireTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onAvailabilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onBoxesCountChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onLootBoxesStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__showMain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_OptionalDevicesAssistantPresenter__onConfigModelUpdated", 
    "_OptionalDevicesAssistantPresenter__onEquipEntered", 
    "_OptionalDevicesAssistantPresenter__onVehicleChanged", 
    "_OptionalDevicesAssistantPresenter__validateWotPlusOptDeviseAssistance", 
    "_STATES_OBSERVER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createOptionalDevicesAssistantPanel", 
    "_finalize", 
    "_getEvents", 
    "_removeOptionalDevicesAssistantPanel", 
    "_wotPlusController", 
    "createToolTipContent", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onEquipEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__validateWotPlusOptDeviseAssistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userHasSubscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._STATES_OBSERVER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._createOptionalDevicesAssistantPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._removeOptionalDevicesAssistantPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.hangar_view.ParallaxView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ParallaxView__onSlide", 
    "_ParallaxView__readParallaxConfig", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_subscribe", 
    "_unsubscribe", 
    "lsCtrl", 
    "lsStoryPointCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.ParallaxView._ParallaxView__onSlide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ParallaxView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.ParallaxView._ParallaxView__readParallaxConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSlideID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ParallaxView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration

### last_stand.gui.impl.lobby.hangar_view.ParallaxView._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ParallaxView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.ParallaxView._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ParallaxView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.ParallaxView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ParallaxView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.SettingsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_SettingsPresenter__Any", 
    "_SettingsPresenter__fillModel", 
    "_SettingsPresenter__onAccountSettingsUpdated", 
    "_SettingsPresenter__onUpdateSetting", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__Any

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (v)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SettingsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SettingsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__onAccountSettingsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsKey, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SettingsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__onUpdateSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SettingsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SettingsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SettingsPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Resources and Configuration

### last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SettingsPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.hangar_view.SettingsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SettingsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### last_stand.gui.impl.lobby.hangar_view.SubstateRouter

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.SubstateRouter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.SubstateRouter.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.SubstateRouter.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.SubstateRouter.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SubstateRouter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onClose", 
    "_onEventDisabled", 
    "_onLoading", 
    "lsCtrl", 
    "onPrbEntitySwitched"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter._onEventDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_VehicleFiltersDataProvider__convertSection", 
    "_VehicleFiltersDataProvider__convertToModel", 
    "_VehicleFiltersDataProvider__onCarouselSettingsChange", 
    "_VehicleFiltersDataProvider__onCarouselTypeChanged", 
    "_VehicleFiltersDataProvider__onResetFilter", 
    "_VehicleFiltersDataProvider__onSaveFilter", 
    "_VehicleFiltersDataProvider__settingsCore", 
    "_VehicleFiltersDataProvider__updateCarousel", 
    "_VehicleFiltersDataProvider__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_generateMappings", 
    "_getBaseSpecialSection", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionKey, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertToModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselTypeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onResetFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onSaveFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateCarousel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._generateMappings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._getBaseSpecialSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_VehicleMenuPresenter__hangarGuiCtrl", 
    "_VehicleMenuPresenter__hangarSpace", 
    "_VehicleMenuPresenter__initMenuEntries", 
    "_VehicleMenuPresenter__onNavigate", 
    "_VehicleMenuPresenter__onVehicleChanged", 
    "_VehicleMenuPresenter__onVehicleChanging", 
    "_VehicleMenuPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "cameraController", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__initMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter.cameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_VehiclesInfoPresenter__customizationService", 
    "_VehiclesInfoPresenter__fillVehicles", 
    "_VehiclesInfoPresenter__onUpdateVehicles", 
    "_VehiclesInfoPresenter__rentalsCtrl", 
    "_VehiclesInfoPresenter__setItem", 
    "_VehiclesInfoPresenter__setupVehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_toModelItem", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._toModelItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.ViewComponent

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

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent"
}

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent"
}

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent"
}

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent"
}

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent"
}

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent"
}

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent"
}

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent"
}

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent"
}

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent"
}

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent"
}

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent"
}

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent"
}

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent"
}

### last_stand.gui.impl.lobby.hangar_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent"
}

### last_stand.gui.impl.lobby.hangar_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent"
}

### last_stand.gui.impl.lobby.hangar_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent"
}

### last_stand.gui.impl.lobby.hangar_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent"
}

### last_stand.gui.impl.lobby.hangar_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent"
}

### last_stand.gui.impl.lobby.hangar_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent"
}

### last_stand.gui.impl.lobby.hangar_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.ViewComponent"
}

### last_stand.gui.impl.lobby.hangar_view.WindowFlags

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

### last_stand.gui.impl.lobby.hangar_view.WindowImpl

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

### last_stand.gui.impl.lobby.hangar_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.WindowImpl"
}

### last_stand.gui.impl.lobby.hangar_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.WindowImpl"
}

### last_stand.gui.impl.lobby.hangar_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.WindowImpl"
}

### last_stand.gui.impl.lobby.hangar_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.WindowImpl"
}

### last_stand.gui.impl.lobby.hangar_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.WindowImpl"
}

### last_stand.gui.impl.lobby.hangar_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.WindowImpl"
}

### last_stand.gui.impl.lobby.hangar_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.WindowImpl"
}

### last_stand.gui.impl.lobby.hangar_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.WindowImpl"
}

### last_stand.gui.impl.lobby.hangar_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_view.WindowImpl"
}

### last_stand.gui.impl.lobby.hangar_view.WindowStatus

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

### last_stand.gui.impl.lobby.hangar_view._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### last_stand.gui.impl.lobby.hangar_view.app_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "appLoader"
  ], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.g_currentPreviewVehicle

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.hangar_view.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.showInfoPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.showLobbyMenu

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.hangar_view.showNarrationWindowView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (useQueue=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.getAnchorParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.isModelLoaded (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.removeVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.visibilityMask (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.space (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.refreshSpace (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.destroy (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.isPremium (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.spaceInited (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.spaceID (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.spacePath (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.spaceLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.inited (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.videoCameraController (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IHangarSpace.updateVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent - **INHERITS** -> gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent.vehicles (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent._LSVehiclesFilterComponent__onCacheResync (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent.destroy (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent.criteria (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent.initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesFilterComponent._LSVehiclesFilterComponent__createVehiclesDict (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.releasePostponed (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.lock (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.isExecuting (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.hasLock (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.unlock (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.append (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.postponedCount (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.postponeActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.INotificationWindowController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.INotificationWindowController.hasWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.app_getter - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.IRoutableView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.IRoutableView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IRoutableView.getRouterModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.HangarView - **INHERITS** -> gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.HangarView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarView._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__onSettingsUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarView._onClose (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.HangarView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.HangarView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__onAboutClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__setBackground (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__onNarrationClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarView._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__onViewLoaded (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__windowStatusChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__fillCore (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__app (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.HangarView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarView._initializeRouter (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarView.getRouterModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarView._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarView._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarView.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarView._HangarView__escapeHandler (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarView._subscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarView._onLoaded (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **INHERITS** -> last_stand.gui.impl.lobby.base_view.BaseView (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__geProgressPointsCountFromTokens (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.BattleResultView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__fillPlayerInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getCreditsBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__checkLootBox (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getPersonalVO (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.BattleResultView._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__fillViewModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.BattleResultView.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.BattleResultView._subscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__fillRewardsInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.BattleResultView._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__playVoiceover (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getDailyProgressPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getProgressPointsBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.BattleResultView.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.BattleResultView._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__filterBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.BattleResultView.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__fillCommonInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getLeaderboardPosition (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.BattleResultView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.BattleResultView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.BattleResultView._BattleResultView__getQuestBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.WindowImpl._onClosed (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.WindowImpl._onMinimize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.WindowImpl.center (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.WindowImpl - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.WindowImpl.area (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.WindowImpl.move (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.WindowImpl.cascade (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.WindowImpl - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.WindowImpl.windowModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.WindowImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.hangar_vehicle_params_presenter.HangarVehicleParamsPresenter (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter._removeConsumables (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter._getDefaultVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleParamsPresenter._getVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ViewComponent.setEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ViewComponent._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ViewComponent._initChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ViewComponent._prepareChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.ViewComponent.dependencies (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ViewComponent._setChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ViewComponent._registerChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ViewComponent._constructChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ViewComponent.prepare (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ViewComponent._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ViewComponent._prepareChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ViewComponent._removeChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ViewComponent._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ViewComponent._unregisterChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ViewComponent._getRoot (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.ViewComponent.dependents (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ViewComponent._getChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ViewComponent.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.LSCrewPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.LSCrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSCrewPresenter._createTankmanModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._STATES_OBSERVER (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.prepare (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._createOptionalDevicesAssistantPanel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onConfigModelUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onEquipEntered (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._removeOptionalDevicesAssistantPanel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__validateWotPlusOptDeviseAssistance (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- last_stand.gui.impl.lobby.hangar_view.HangarWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclesInfoPresenter._toModelItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ParallaxView - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.ParallaxView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ParallaxView._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ParallaxView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.ParallaxView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.ParallaxView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ParallaxView._subscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ParallaxView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ParallaxView._ParallaxView__readParallaxConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ParallaxView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ParallaxView._ParallaxView__onSlide (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__fillVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__onBPVehiclesPointsUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__onVehicleClientStateChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__onUpdateVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__updateVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._getDailyXPFactor (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._getMaxBpScore (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__getVehicleStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__convertToStatisticsModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__onPlatoonMembersUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- last_stand.gui.impl.lobby.hangar_view.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.impl.lobby.hangar_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter._onClose (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.SwitcherPresenter._onEventDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SubstateRouter - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.SubstateRouter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.SubstateRouter.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SubstateRouter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.SubstateRouter.onEnterState (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SubstateRouter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.SubstateRouter.isObservingState (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SubstateRouter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.SubstateRouter.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel.allVehicles (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarSettingsModel.getAllVehiclesType (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onServerSettingsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__showMain (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__fillEventInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter.prepare (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onAvailabilityChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEventExpireTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateBoxesCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onLootBoxesStatusChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onBoxesCountChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onSaveFilter (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselSettingsChange (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselTypeChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateCarousel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onResetFilter (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._generateMappings (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertToModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehicleFiltersDataProvider._getBaseSpecialSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter.cameraController (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onNavigate (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__updateModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanging (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehicleMenuPresenter._VehicleMenuPresenter__initMenuEntries (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter._STATES_OBSERVER (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter._createAmmunitionGroupsController (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LastStandLoadoutPresenter._VIEW_MODEL (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSBattleCarouselFilter - **INHERITS** -> gui.filters.carousel_filter.CarouselFilter (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.LSBattleCarouselFilter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSBattleCarouselFilter.load (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSBattleCarouselFilter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSBattleCarouselFilter.save (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.AccountStyles - **INHERITS** -> gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.AccountStyles - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.AccountStyles._AccountStyles__updateCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.AccountStyles - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.AccountStyles._AccountStyles__onCacheResync (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.AccountStyles - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.AccountStyles.vehiclesWith3DStyles (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.AccountStyles - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.AccountStyles.criteria (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.AccountStyles - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.AccountStyles.initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.AccountStyles - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.AccountStyles.destroy (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.AccountStyles - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.AccountStyles.recalculate (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ISettingsCore.clearStorages (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.ISettingsCore.isReady (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ISettingsCore.revertSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ISettingsCore.applySetting (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ISettingsCore.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ISettingsCore.applyStorages (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.ISettingsCore.interfaceScale (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ISettingsCore.packSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ISettingsCore.isSettingChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ISettingsCore.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.ISettingsCore.serverSettings (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ISettingsCore.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ISettingsCore.previewSetting (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ISettingsCore.getSetting (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ISettingsCore.getApplyMethod (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.ISettingsCore.storages (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.ISettingsCore.options (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ISettingsCore.applySettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ISettingsCore.confirmChanges (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SettingsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.SettingsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SettingsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__onUpdateSetting (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SettingsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SettingsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__Any (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SettingsPresenter - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.SettingsPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.SettingsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__fillModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SettingsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.SettingsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.SettingsPresenter._SettingsPresenter__onAccountSettingsUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view - **IMPORTS** -> logging (Runtime module namespace reference)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onGoBuyVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._getCallbacks (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onCacheResync (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__getTelecomRentStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._getIsBpEntityValid (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onGoRecoverVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__updateSelectedModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__getCurrentArenaBonusType (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__updateModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onTelecomPendingRentChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onBuySlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onBattlePassSettingsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__isTelecomRentalsEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__prbEntity (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onTokensUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onSelectVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.router_model.RouterModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarViewModel.setIsLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarViewModel.getShowDailyAnim (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarViewModel.setShowDailyAnim (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarViewModel.setIsLoadedSetup (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarViewModel.getIsInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarViewModel.getIsLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarViewModel.getIsLoadedSetup (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarViewModel.getSelectedStory (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarViewModel.setIsInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.HangarViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.HangarViewModel.setSelectedStory (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__fillVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__updateCompletedVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__getDailyModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__onSyncQuestCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__getDailyQuest (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter.account (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.LSVehiclesDailyPresenter._LSVehiclesDailyPresenter__onUpdateVehiclesProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.DifficultyView.onUnitPlayerRemoved (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.DifficultyView._DifficultyView__updateLevelStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.DifficultyView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.DifficultyView.onUnitPlayerAdded (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.DifficultyView._DifficultyView__onUpdateDifficultyLevelsViewState (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.DifficultyView._DifficultyView__select (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.DifficultyView.onUnitPlayerRolesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.DifficultyView._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.DifficultyView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.DifficultyView.onUnitFlagsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.DifficultyView.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.DifficultyView._DifficultyView__selectLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.DifficultyView._subscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.DifficultyView._DifficultyView__updateMissionsStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.DifficultyView._DifficultyView__onSwitchLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.DifficultyView.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.DifficultyView.prbEntity (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.DifficultyView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.DifficultyView._DifficultyView__fillViewModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.ExtendedTextTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.ExtendedTextTooltip - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.ExtendedTextTooltip - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.IGuiLoader.scale (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.IGuiLoader.resourceManager (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.IGuiLoader.uiLogger (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.IGuiLoader.formatters (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IGuiLoader.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.IGuiLoader.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.IGuiLoader.layoutManager (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.IGuiLoader.windowsManager (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.IGuiLoader.systemLocale (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.IGuiLoader.tutorial (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenDeleteConfirm (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDiscardAndExit (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showDeleteConfirmDialog (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onCreatePlaylist (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showImportConfirmDialog (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDeletePlaylist (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistCreation (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyEditFlagChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__goBack (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifiedPlaylistDiscarded (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSavePlaylist (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._getSelectedID (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onEnabledStatusChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenImportConfirm (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyClean (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._setSelectedID (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showParamDialog (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onGoToAboutVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSelectPlaylist (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__closeDialog (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__refillModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistDeletion (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifyPlaylist (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onPlaylistSaved (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter - **INHERITS** -> gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._getCallbacks (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__updateModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__requestClanEmblem (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__clansMenuItemExists (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__onServerSettingsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter.onClanEmblem32x32Received (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._navigateTo (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.MainMenuPresenter._MainMenuPresenter__removeClanIconFromMemory (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.KeyBindingsModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.settings_model.SettingsModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_view.KeyBindingsModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.KeyBindingsModel.getVehicleMenuType (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_view.KeyBindingsModel - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.hangar_view.KeyBindingsModel.vehicleMenu (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_view.KeyBindingsModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.hangar_view.KeyBindingsModel._initialize (Runtime class dictionary)