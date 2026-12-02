# gui.impl.lobby.user_missions.hub.hub_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hub.hub_view
- **Objects:** 143
- **Updated:** 2026-12-02 11:13:50

## Objects

### gui.impl.lobby.user_missions.hub.hub_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hub/hub_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "BasicMissionsTab", 
    "ChallengeMissionsTab", 
    "DailyTabs", 
    "EVENT_BUS_SCOPE", 
    "HubView", 
    "HubViewModel", 
    "IWinbackController", 
    "OrderedDict", 
    "R", 
    "TABS", 
    "TabId", 
    "TabModel", 
    "UpdateChildrenMixin", 
    "UserMissionsEvent", 
    "ViewComponent", 
    "Winback", 
    "absolute_import", 
    "collectDynamicUmgIntroPresenters", 
    "dependency", 
    "g_eventBus", 
    "g_playerEvents", 
    "getWinbackSetting", 
    "setWinbackSetting", 
    "showWinbackIntroView", 
    "typing", 
    "umgConfigSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_BasicMissionsTab__isCampaignActive", 
    "_BasicMissionsTab__isCampaignCompleted", 
    "_BasicMissionsTab__isCampaignEnabled", 
    "_BasicMissionsTab__isCampaignStarted", 
    "_BasicMissionsTab__isPMOperationDisabled", 
    "_BasicMissionsTab__onCacheSyncCompleted", 
    "_BasicMissionsTab__onConfigModelUpdated", 
    "_BasicMissionsTab__onInventoryCacheSyncCompleted", 
    "_BasicMissionsTab__onServerSettingsChanged", 
    "_BasicMissionsTab__onVehiclesInventorySyncCompleted", 
    "_BasicMissionsTab__updatePersonalMissionSection", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getChildComponents", 
    "_getEvents", 
    "_onLoaded", 
    "_updateDailyBlockStatus", 
    "eventsCache", 
    "itemsCache", 
    "lobbyContext", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__isCampaignActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__isCampaignCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__isCampaignEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__isCampaignStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__isPMOperationDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__onCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__onInventoryCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__onVehiclesInventorySyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__updatePersonalMissionSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab"
}

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._updateDailyBlockStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_ChallengeMissionsTab__challenges", 
    "_ChallengeMissionsTab__chooseSelectedChallenge", 
    "_ChallengeMissionsTab__customizationService", 
    "_ChallengeMissionsTab__getAvailability", 
    "_ChallengeMissionsTab__getAvailableChallengesIDs", 
    "_ChallengeMissionsTab__itemsCache", 
    "_ChallengeMissionsTab__onAction", 
    "_ChallengeMissionsTab__onMoneyUpdated", 
    "_ChallengeMissionsTab__onSelectedChallengeChanged", 
    "_ChallengeMissionsTab__onSettingsChanged", 
    "_ChallengeMissionsTab__onVehiclesSyncCompleted", 
    "_ChallengeMissionsTab__openPreview", 
    "_ChallengeMissionsTab__setVisitedChallenge", 
    "_ChallengeMissionsTab__updateChallengePack", 
    "_ChallengeMissionsTab__updateChallenges", 
    "_ChallengeMissionsTab__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "selectedChallenge", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__chooseSelectedChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__getAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__getAvailableChallengesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__onMoneyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__onSelectedChallengeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__onVehiclesSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__openPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__setVisitedChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__updateChallengePack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__updateChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.selectedChallenge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.DailyTabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "PREMIUM_MISSIONS", 
    "QUESTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.HubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_HubView__changeTab", 
    "_HubView__createTab", 
    "_HubView__isWinbackIntroShown", 
    "_HubView__onConfigModelUpdated", 
    "_HubView__onContentLayoutChanged", 
    "_HubView__onTabChange", 
    "_HubView__onTransitionToMission", 
    "_HubView__showWinbackIntroScreen", 
    "_HubView__update", 
    "_HubView__updateTab", 
    "_HubView__winbackController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents", 
    "_getEvents", 
    "_getListeners", 
    "_onLoaded", 
    "_updateTabs", 
    "getTabView", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__changeTab

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__createTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabID, title)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__isWinbackIntroShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__onContentLayoutChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__onTabChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__onTransitionToMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__showWinbackIntroScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView"
}

### gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__updateTab

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.HubView._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView"
}

### gui.impl.lobby.user_missions.hub.hub_view.HubView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.HubView._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.HubView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.HubView._updateTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.HubView.getTabView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.HubView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.HubViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getCurrentTabId", 
    "getTabsList", 
    "getTabsListType", 
    "onContentLayoutChanged", 
    "onTabChange", 
    "setCurrentTabId", 
    "setTabsList"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.HubViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.HubViewModel.getCurrentTabId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.HubViewModel.getTabsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.HubViewModel.getTabsListType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.HubViewModel.setCurrentTabId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.HubViewModel.setTabsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.getQuestIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.getQuestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.getWinbackBattlesCountLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.hasWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Store and Purchases

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isModeAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isProgressionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isPromoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Store and Purchases

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isWinbackQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.parseOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Store and Purchases

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.winbackConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.winbackPromoURL

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.winbackQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.hub_view.TABS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_OrderedDict__hardroot", 
      "type": "BWAutoImport._Link"
    }, 
    {
      "name": "_OrderedDict__root", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_OrderedDict__map", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "BWAutoImport.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.TabId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BASIC", 
    "CHALLENGES", 
    "COMMON", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.TabId._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.TabId"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.TabModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getTitle", 
    "setId", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.TabModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.TabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.TabModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.TabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.TabModel.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.TabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.TabModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.TabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.TabModel.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.TabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.UpdateChildrenMixin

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
    "update"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.UpdateChildrenMixin.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.UpdateChildrenMixin"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.UserMissionsEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CHANGE_CONTENT_LAYOUT", 
    "CHANGE_TAB", 
    "TRANSITION_TO_MISSION"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent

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

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.hub_view.Winback

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_SELECTOR_SETTINGS_BULLET_SHOWN", 
    "COMPLETED_STARTING_QUEST_COUNT", 
    "INTRO_SHOWN", 
    "WINBACK_SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.collectDynamicUmgIntroPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.getWinbackSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.setWinbackSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.hub_view.showWinbackIntroView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

## Relationships

- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.HubView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__showWinbackIntroScreen (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.HubView._getListeners (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.hub_view.HubView.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.hub_view.HubView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__updateTab (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__changeTab (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.HubView._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__onTabChange (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.HubView.getTabView (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__onTransitionToMission (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__isWinbackIntroShown (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__createTab (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.HubView._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__onContentLayoutChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.HubView._updateTabs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.HubView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **INHERITS** -> gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__setVisitedChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__getAvailability (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__openPreview (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__onVehiclesSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.selectedChallenge (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__updateChallengePack (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__onSelectedChallengeChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__onAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__onMoneyUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__chooseSelectedChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__updateChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__getAvailableChallengesIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.Winback - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.UpdateChildrenMixin - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.UpdateChildrenMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.UpdateChildrenMixin.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.HubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.HubViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.HubViewModel.getTabsList (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.HubViewModel.getCurrentTabId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.HubViewModel.setCurrentTabId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.HubViewModel.getTabsListType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubViewModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.HubViewModel.setTabsList (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.TabId - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.TabId - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.TabId._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab - **INHERITS** -> gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__onVehiclesInventorySyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__isCampaignCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__isCampaignStarted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__isPMOperationDisabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__isCampaignActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._updateDailyBlockStatus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__onCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__updatePersonalMissionSection (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__isCampaignEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__onInventoryCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._onLoaded (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.TabModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.TabModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.TabModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.TabModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.TabModel.getId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.TabModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.TabModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.TabModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.TabModel.setId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.TabModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.TabModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.DailyTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isFinished (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.getQuestType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.hub_view - **EXPOSES_RUNTIME_INSTANCE** -> BWAutoImport.OrderedDict (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hub.hub_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.hub_view - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hub.hub_view.UserMissionsEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)