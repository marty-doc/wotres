# gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter
- **Objects:** 165
- **Updated:** 2026-12-02 11:13:53

## Objects

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/daily_missions_block_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "BaseMissionsBlockPresenter", 
    "BigWorld", 
    "DAILY_QUESTS_CONFIG", 
    "DailyMissionModel", 
    "DailyMissionsBlockModel", 
    "DailyMissionsBlockPresenter", 
    "DailyRerollTooltip", 
    "EventInfoModel", 
    "IEventsCache", 
    "ILobbyContext", 
    "PremiumConfigs", 
    "R", 
    "SystemMessages", 
    "absolute_import", 
    "args2params", 
    "dailyQuestsSortFunc", 
    "daily_quests", 
    "decorators", 
    "dependency", 
    "getNewCommonEvents", 
    "getRerollTimeout", 
    "isDailyQuestsEnable", 
    "isPremiumPlusAccount", 
    "isPremiumQuestsEnable", 
    "isRerollEnabled", 
    "markQuestProgressAsViewed", 
    "needToUpdateQuestsInModelByIds", 
    "time_utils", 
    "typing", 
    "viewvalues", 
    "visitEventsGUI"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.BaseMissionsBlockPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_disableCompletedQuestAnimation", 
    "_fillMissionModel", 
    "_onLeaveTab"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.BaseMissionsBlockPresenter._disableCompletedQuestAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.BaseMissionsBlockPresenter"
}

**Additional Topics:** Missions and Objectives, Animation, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.BaseMissionsBlockPresenter._fillMissionModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mm, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.BaseMissionsBlockPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.BaseMissionsBlockPresenter._onLeaveTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.BaseMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DAILY_QUESTS_CONFIG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

daily_quests_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives, Resources and Configuration, User Interface, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIsRerollEnabled", 
    "setIsRerollEnabled"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.common.mission_base_model.MissionBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionModel.getIsRerollEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionModel.setIsRerollEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BONUS_CARD_DEFAULT_ID", 
    "_initialize", 
    "bonusMission", 
    "getAreAllMissionsCompleted", 
    "getBonusMissionType", 
    "getMissionsList", 
    "getMissionsListType", 
    "getTimeToMissionsUpdate", 
    "getTimeToNextRerol", 
    "onReroll", 
    "setAreAllMissionsCompleted", 
    "setMissionsList", 
    "setTimeToMissionsUpdate", 
    "setTimeToNextRerol"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel.bonusMission

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel.getAreAllMissionsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel.getBonusMissionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel.getMissionsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel.getMissionsListType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel.getTimeToMissionsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel.getTimeToNextRerol

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel.setAreAllMissionsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel.setMissionsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel.setTimeToMissionsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel.setTimeToNextRerol

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter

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

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__fillDailyMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__getCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__getCountdownF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__onReRoll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._arePremiumDailyMissionsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._cancelRerollTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Timers and Scheduling

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._disableCompletedQuestAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Missions and Objectives, Animation, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._markQuestsAsVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._onPremiumTypeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._onRerollTimerEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Timers and Scheduling

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._updateCountDowns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._updateCountdownUntilNextDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._updateCountdownUntilNextReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._updateHasPremiumMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._updateRerollEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyRerollTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "_rerollInterval", 
    "_timeLeft", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyRerollTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyRerollTooltip"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyRerollTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyRerollTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "NO_BONUS_COUNT", 
    "_getActiveDateTimeString", 
    "_getDailyProgressResetTimeUTC", 
    "_getDateTimeString", 
    "_getStatus", 
    "_getTillTimeString", 
    "_getWeeklyProgressResetTimeUTC", 
    "getDailyProgressResetTimeDelta", 
    "getTimerMsg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel._getActiveDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel._getDailyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel._getDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel._getStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel._getTillTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel._getWeeklyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel.getDailyProgressResetTimeDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel.getTimerMsg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache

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

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Events and Handlers, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.PremiumConfigs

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

**Additional Topics:** Resources and Configuration, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.R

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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.dailyQuestsSortFunc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (q)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.getNewCommonEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (events)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.getRerollTimeout

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Timers and Scheduling

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.isDailyQuestsEnable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.isPremiumPlusAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.isPremiumQuestsEnable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, User Interface, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.isRerollEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.markQuestProgressAsViewed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.needToUpdateQuestsInModelByIds

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quests, questIdsInModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.visitEventsGUI

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (events)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

## Relationships

- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel._getDateTimeString (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel.getTimerMsg (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel._getTillTimeString (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel._getStatus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter - **IMPORTS** -> gui.server_events.daily_quests (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._onRerollTimerEnd (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._updateCountdownUntilNextDay (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._cancelRerollTimer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._arePremiumDailyMissionsCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__fillDailyMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__getCountdown (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__getCountdownF (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._updateCountDowns (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._updateHasPremiumMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._disableCompletedQuestAnimation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._updateCountdownUntilNextReroll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._onPremiumTypeChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__onReRoll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._markQuestsAsVisited (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockPresenter._updateRerollEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.common.mission_base_model.MissionBaseModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionModel.setIsRerollEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionModel.getIsRerollEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.BaseMissionsBlockPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.BaseMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.BaseMissionsBlockPresenter._onLeaveTab (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.BaseMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.BaseMissionsBlockPresenter._disableCompletedQuestAnimation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.BaseMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.BaseMissionsBlockPresenter._fillMissionModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.PremiumConfigs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel.bonusMission (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel.setTimeToMissionsUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel.setTimeToNextRerol (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel.setMissionsList (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel.getBonusMissionType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel.getAreAllMissionsCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel.getTimeToNextRerol (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel.getTimeToMissionsUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel.getMissionsListType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel.setAreAllMissionsCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyMissionsBlockModel.getMissionsList (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyRerollTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyRerollTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyRerollTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyRerollTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.DailyRerollTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.daily_missions_block_presenter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)