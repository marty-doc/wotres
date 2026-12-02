# gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter
- **Objects:** 214
- **Updated:** 2026-12-02 11:13:52

## Objects

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/daily_missions_section_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "DAILY_QUESTS_CONFIG", 
    "DailyMissionsBlockPresenter", 
    "DailyMissionsSectionModel", 
    "DailyMissionsSectionPresenter", 
    "EVENT_BUS_SCOPE", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "PremiumConfigs", 
    "PremiumDailyMissionsBlockPresenter", 
    "R", 
    "RewardProgressBlockPresenter", 
    "RewardProgressTypes", 
    "TAB_ID", 
    "TabId", 
    "UpdateChildrenMixin", 
    "UserMissionsEvent", 
    "ViewComponent", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "isDailyQuestsEnable", 
    "isPremiumPlusAccount", 
    "isPremiumQuestsEnable"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DAILY_QUESTS_CONFIG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

daily_quests_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives, Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_DailyMissionsBlockPresenter__fillDailyMissions", 
    "_DailyMissionsBlockPresenter__getCountdown", 
    "_DailyMissionsBlockPresenter__getCountdownF", 
    "_DailyMissionsBlockPresenter__onReRoll", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_arePremiumDailyMissionsCompleted", 
    "_cancelRerollTimer", 
    "_disableCompletedQuestAnimation", 
    "_finalize", 
    "_getEvents", 
    "_markQuestsAsVisited", 
    "_onLoading", 
    "_onPremiumTypeChanged", 
    "_onRerollTimerEnd", 
    "_onServerSettingsChanged", 
    "_onSyncCompleted", 
    "_updateCountDowns", 
    "_updateCountdownUntilNextDay", 
    "_updateCountdownUntilNextReroll", 
    "_updateHasPremiumMissions", 
    "_updateModel", 
    "_updateRerollEnabled", 
    "createToolTipContent", 
    "eventsCache", 
    "lobbyContext", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__fillDailyMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__getCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__getCountdownF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__onReRoll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._arePremiumDailyMissionsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._cancelRerollTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Timers and Scheduling

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._disableCompletedQuestAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Missions and Objectives, Animation, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._markQuestsAsVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._onPremiumTypeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._onRerollTimerEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Timers and Scheduling

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateCountDowns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateCountdownUntilNextDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateCountdownUntilNextReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateHasPremiumMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateRerollEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "dailyMissionsBlockStatus", 
    "getDailyMissionsBlockStatusType", 
    "getPremiumDailyMissionsBlockStatusType", 
    "getRewardProgressBlockStatusType", 
    "getTargetQuestId", 
    "premiumDailyMissionsBlockStatus", 
    "rewardProgressBlockStatus", 
    "setTargetQuestId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.dailyMissionsBlockStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.getDailyMissionsBlockStatusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.getPremiumDailyMissionsBlockStatusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.getRewardProgressBlockStatusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.getTargetQuestId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.premiumDailyMissionsBlockStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.rewardProgressBlockStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.setTargetQuestId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_DailyMissionsSectionPresenter__addRewardProgressChild", 
    "_DailyMissionsSectionPresenter__onServerSettingsChanged", 
    "_DailyMissionsSectionPresenter__onTabChange", 
    "_DailyMissionsSectionPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__addRewardProgressChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__onTabChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ume)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Vehicles

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumConfigs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DAILY_BONUS", 
    "IS_PREFERRED_MAPS_ENABLED", 
    "PIGGY_BANK", 
    "PREFERRED_MAPS", 
    "PREM_QUESTS", 
    "PREM_SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Missions and Objectives, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_PremiumDailyMissionsBlockPresenter__onBuyPremiumBtn", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_markQuestsAsVisited", 
    "_onLoading", 
    "_onPremiumTypeChanged", 
    "_onServerSettingsChanged", 
    "_onSyncCompleted", 
    "_updateModel", 
    "eventsCache", 
    "gameSession", 
    "lobbyContext", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._PremiumDailyMissionsBlockPresenter__onBuyPremiumBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._markQuestsAsVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._onPremiumTypeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.R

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

**Additional Topics:** XML and Game Configuration, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createWinbackQuestModel", 
    "_getEvents", 
    "_getWinbackOffersState", 
    "_markQuestsAsVisited", 
    "_onLoading", 
    "_onServerSettingsChanged", 
    "_onSyncCompleted", 
    "_onTakeAllReward", 
    "_onTakeReward", 
    "_onUpdateBattlePassData", 
    "_onWinbackConfigUpdated", 
    "_updateBattlePassData", 
    "_updateCommonData", 
    "_updateEpicQuestProgress", 
    "_updateModel", 
    "_updateOffersData", 
    "_updateWinbackData", 
    "_updateWinbackQuestProgress", 
    "battlePassController", 
    "createToolTipContent", 
    "eventsCache", 
    "itemsCache", 
    "lobbyContext", 
    "progressType", 
    "viewModel", 
    "winbackController"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._createWinbackQuestModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questNumber, questData, packer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._getWinbackOffersState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._markQuestsAsVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onTakeAllReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onUpdateBattlePassData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onWinbackConfigUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateBattlePassData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateEpicQuestProgress

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateOffersData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateWinbackData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateWinbackQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter.progressType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DISABLED", 
    "EPICQUEST", 
    "WINBACK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressTypes"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.TAB_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

basic

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.TabId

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.TabId._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.TabId"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.UpdateChildrenMixin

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.UpdateChildrenMixin.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.UpdateChildrenMixin"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.UserMissionsEvent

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent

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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.isDailyQuestsEnable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.isPremiumPlusAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.isPremiumQuestsEnable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration, Store and Purchases

## Relationships

- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._PremiumDailyMissionsBlockPresenter__onBuyPremiumBtn (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._onPremiumTypeChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._markQuestsAsVisited (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateOffersData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateWinbackData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateEpicQuestProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateBattlePassData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onWinbackConfigUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._getWinbackOffersState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onTakeAllReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onUpdateBattlePassData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._markQuestsAsVisited (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._createWinbackQuestModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onTakeReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateWinbackQuestProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateCommonData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter.progressType (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._onRerollTimerEnd (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateCountdownUntilNextDay (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._cancelRerollTimer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._arePremiumDailyMissionsCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__fillDailyMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__getCountdown (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__getCountdownF (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateCountDowns (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateHasPremiumMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._disableCompletedQuestAnimation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateCountdownUntilNextReroll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._onPremiumTypeChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__onReRoll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._markQuestsAsVisited (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateRerollEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.UpdateChildrenMixin - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.UpdateChildrenMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.UpdateChildrenMixin.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.TabId - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.TabId - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.TabId._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumConfigs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressTypes - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressTypes._member_type_ (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.UserMissionsEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__addRewardProgressChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__onTabChange (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.dailyMissionsBlockStatus (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.getPremiumDailyMissionsBlockStatusType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.getTargetQuestId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.rewardProgressBlockStatus (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.getDailyMissionsBlockStatusType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.premiumDailyMissionsBlockStatus (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.getRewardProgressBlockStatusType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.setTargetQuestId (Runtime class dictionary)