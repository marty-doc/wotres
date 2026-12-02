# gui.impl.lobby.battle_matters.battle_matters_main_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.battle_matters.battle_matters_main_view
- **Objects:** 350
- **Updated:** 2026-12-02 11:10:34

## Objects

### gui.impl.lobby.battle_matters.battle_matters_main_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_matters/battle_matters_main_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 56, 
  "attribute_names": [
    "AdditionalRewardsTooltip", 
    "BattleMattersMainRewardView", 
    "BattleMattersMainView", 
    "BattleMattersMainViewModel", 
    "BattleMattersMissionComponent", 
    "BattleMattersPausedView", 
    "BattleMattersRewardsViewWindow", 
    "BattleMattersTokenTooltipView", 
    "BattleMattersVehicleSelectionView", 
    "BattleMattersViewMeta", 
    "BigWorld", 
    "CARDS_CONFIG_XML_PATH", 
    "IAppLoader", 
    "IBattleMattersController", 
    "IEventsCache", 
    "ILobbyContext", 
    "IManualController", 
    "ISettingsCore", 
    "InjectComponentAdaptor", 
    "IntermediateQuestModel", 
    "MENU", 
    "OnceOnlyHints", 
    "QuestCardSections", 
    "QuestViewModel", 
    "R", 
    "State", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewKey", 
    "ViewSettings", 
    "ViewStatus", 
    "WindowStatus", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "battleMattersSortKey", 
    "bonusesSortKey", 
    "createBackportTooltipDecorator", 
    "dependency", 
    "g_clanCache", 
    "getBattleMattersBonusPacker", 
    "logging", 
    "nextTick", 
    "packMissionsBonusModelAndTooltipData", 
    "resource_helper", 
    "showBattleMattersMainReward", 
    "showDelayedReward", 
    "showHangar", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillBonusesArray", 
    "_getHeader", 
    "_getHeaderCount", 
    "_getHeaderWithCount", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip._fillBonusesArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonusModels, array)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip._getHeaderCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip._getHeaderWithCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_BattleMattersMainRewardView__battleMattersController", 
    "_BattleMattersMainRewardView__eventsCache", 
    "_BattleMattersMainRewardView__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_initialize", 
    "onBack", 
    "onClose", 
    "onPreview", 
    "onStateChanged", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView._BattleMattersMainRewardView__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView.onBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView.onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView.onPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "_BattleMattersMainView__appLoader", 
    "_BattleMattersMainView__battleMattersController", 
    "_BattleMattersMainView__compensationQuestsStatus", 
    "_BattleMattersMainView__createQuestModel", 
    "_BattleMattersMainView__createQuestProgressModel", 
    "_BattleMattersMainView__currentQuestIdx", 
    "_BattleMattersMainView__eventsCache", 
    "_BattleMattersMainView__getBattleMattersData", 
    "_BattleMattersMainView__getCurrentQuestIdx", 
    "_BattleMattersMainView__getMissionPage", 
    "_BattleMattersMainView__isRegularQuestCompleted", 
    "_BattleMattersMainView__lobbyContext", 
    "_BattleMattersMainView__manualController", 
    "_BattleMattersMainView__onAnimForQuest", 
    "_BattleMattersMainView__onSelectDelayedReward", 
    "_BattleMattersMainView__onShowMainReward", 
    "_BattleMattersMainView__onShowManual", 
    "_BattleMattersMainView__onShowManualForQuest", 
    "_BattleMattersMainView__onSyncCompleted", 
    "_BattleMattersMainView__onWindowStatusChanged", 
    "_BattleMattersMainView__questCardsDescriptions", 
    "_BattleMattersMainView__readXML", 
    "_BattleMattersMainView__saveLastSeenProgress", 
    "_BattleMattersMainView__settingsCore", 
    "_BattleMattersMainView__tooltips", 
    "_BattleMattersMainView__update", 
    "_BattleMattersMainView__updateCompensationQuestStatus", 
    "_BattleMattersMainView__updateLastSeenProgressForQuest", 
    "_BattleMattersMainView__updateQuestProgress", 
    "_BattleMattersMainView__updateQuests", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_initialize", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__createQuestModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest, currentQuest, lastSeenQuestInProgressIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__createQuestProgressModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__getBattleMattersData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__getCurrentQuestIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__getMissionPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__isRegularQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__onAnimForQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__onSelectDelayedReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Timers and Scheduling

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__onShowMainReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__onShowManual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__onShowManualForQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__readXML

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__saveLastSeenProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__updateCompensationQuestStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__updateLastSeenProgressForQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questsModel, lastSeenQuestInProgressIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__updateQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questProgressModel, regularQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__updateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_BattleMattersMissionComponent__battleMattersController", 
    "_BattleMattersMissionComponent__checkHint", 
    "_BattleMattersMissionComponent__onStateChanged", 
    "_BattleMattersMissionComponent__settingsCore", 
    "_addInjectContentListeners", 
    "_destroy", 
    "_getComponentClass", 
    "_makeInjectView", 
    "_onPopulate", 
    "_onViewReady", 
    "_removeInjectContentListeners", 
    "isVehicleSelectionShown", 
    "markVisited", 
    "updateState"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
    "gui.Scaleform.daapi.view.meta.BattleMattersViewMeta.BattleMattersViewMeta"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent._BattleMattersMissionComponent__checkHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent._BattleMattersMissionComponent__onStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent._addInjectContentListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent._destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent._getComponentClass

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent._onPopulate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent._onViewReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent._removeInjectContentListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent.isVehicleSelectionShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent.markVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent.updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersPausedView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_BattleMattersPausedView__battleMattersController", 
    "_BattleMattersPausedView__gotoHangar", 
    "_BattleMattersPausedView__onStateChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersPausedView._BattleMattersPausedView__gotoHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersPausedView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersPausedView._BattleMattersPausedView__onStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersPausedView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersPausedView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersPausedView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersPausedView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersPausedView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersRewardsViewWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyNotificationWindow"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersTokenTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattleMattersTokenTooltipView__battleMattersController", 
    "_BattleMattersTokenTooltipView__itemsCache", 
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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersTokenTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersTokenTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersTokenTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersTokenTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_BattleMattersVehicleSelectionView__filterPopover", 
    "_BattleMattersVehicleSelectionView__filters", 
    "_BattleMattersVehicleSelectionView__getIdByCD", 
    "_BattleMattersVehicleSelectionView__isFilterEmpty", 
    "_BattleMattersVehicleSelectionView__nationFit", 
    "_BattleMattersVehicleSelectionView__resetFilters", 
    "_BattleMattersVehicleSelectionView__savedCD", 
    "_BattleMattersVehicleSelectionView__selectableBonus", 
    "_BattleMattersVehicleSelectionView__typeFit", 
    "_BattleMattersVehicleSelectionView__vehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_battleMattersController", 
    "_comparisonBasket", 
    "_finalize", 
    "_getEvents", 
    "_itemsCache", 
    "_onLoading", 
    "_selectableBonusManager", 
    "_update", 
    "_updateVehicles", 
    "createPopOverContent", 
    "handleOnStateChanged", 
    "onCompareVehicle", 
    "onResetFilter", 
    "onShowVehicle", 
    "onUpdateFilter", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__getIdByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__isFilterEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__nationFit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__resetFilters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__typeFit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView._selectableBonusManager

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView._updateVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView.handleOnStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView.onCompareVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView.onResetFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView.onShowVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView.onUpdateFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_hideViewS", 
    "as_setPlaceIdS", 
    "as_showViewS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MissionsViewBaseMeta.MissionsViewBaseMeta"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersViewMeta.as_hideViewS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersViewMeta"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersViewMeta.as_setPlaceIdS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, placeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersViewMeta"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersViewMeta.as_showViewS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersViewMeta"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "fini", 
    "getBattleMattersQuests", 
    "getCompensationBattleMattersQuests", 
    "getCompletedBattleMattersQuests", 
    "getCompletedBattleMattersQuestsCount", 
    "getCountBattleMattersQuests", 
    "getCurrentQuest", 
    "getDelayedRewardCurrencyToken", 
    "getDelayedRewardToken", 
    "getFinalQuest", 
    "getIntermediateQuests", 
    "getNotCompletedBattleMattersQuests", 
    "getQuestByIdx", 
    "getQuestProgress", 
    "getQuestsWithDelayedReward", 
    "getRegularBattleMattersQuests", 
    "getSelectedVehicle", 
    "hasAccessToken", 
    "hasDelayedRewards", 
    "hasDelayedRewardsInQuest", 
    "hasLinkedIntermediateQuest", 
    "init", 
    "isActive", 
    "isBattleMattersQuest", 
    "isBattleMattersQuestID", 
    "isCompensationBattleMattersQuest", 
    "isCompensationBattleMattersQuestID", 
    "isEnabled", 
    "isFinalQuest", 
    "isFinished", 
    "isIntermediateBattleMattersQuest", 
    "isIntermediateBattleMattersQuestID", 
    "isPaused", 
    "isRegularBattleMattersQuest", 
    "isRegularBattleMattersQuestID", 
    "onFinish", 
    "onStateChanged", 
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getCompensationBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getCountBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getCurrentQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getDelayedRewardCurrencyToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getDelayedRewardToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getIntermediateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getNotCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getQuestByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getQuestsWithDelayedReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getRegularBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.hasAccessToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.hasDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.hasDelayedRewardsInQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.hasLinkedIntermediateQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isCompensationBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isCompensationBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isIntermediateBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isIntermediateBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isRegularBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isRegularBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.progressWatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.showAwardView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController.getNewContentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController.getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController.isActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController.pageFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pageType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_InjectComponentAdaptor__gui", 
    "_InjectComponentAdaptor__injected", 
    "_InjectComponentAdaptor__onViewStatusChanged", 
    "_InjectComponentAdaptor__view", 
    "_addInjectContentListeners", 
    "_createInjectView", 
    "_destroyInjected", 
    "_dispose", 
    "_injectView", 
    "_makeInjectView", 
    "_onPopulate", 
    "_populate", 
    "_removeInjectContentListeners", 
    "getInjectView", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor._addInjectContentListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor._createInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor._destroyInjected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor._injectView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor._onPopulate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor._removeInjectContentListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor.getInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor.isFlashComponentRegistered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor.registerFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, alias, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor.unregisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getQuestIdx", 
    "getRewards", 
    "getRewardsType", 
    "setQuestIdx", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel.getQuestIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel.setQuestIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER_BONUS_BOOSTER_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_FL_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_XP", 
    "BOOSTER_BONUS_ENUM", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_ENUM", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_REPAIR", 
    "BOOSTER_DESCRIPTION_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_EFFECTTIME", 
    "BOOSTER_DESCRIPTION_EFFECTVALUETIME", 
    "BOOSTER_DESCRIPTION_ENUM", 
    "BOOSTER_INFLUENCE_BOOSTER_CREDITS", 
    "BOOSTER_INFLUENCE_BOOSTER_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FL_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_XP", 
    "BOOSTER_INFLUENCE_ENUM", 
    "BOOSTER_LABEL_BOOSTER_CREDITS", 
    "BOOSTER_LABEL_BOOSTER_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_XP", 
    "BOOSTER_LIMIT_BOOSTER_FL_XP", 
    "BOOSTER_LIMIT_ENUM", 
    "BOOSTER_QUALITY_BIG", 
    "BOOSTER_QUALITY_ENUM", 
    "BOOSTER_QUALITY_MEDIUM", 
    "BOOSTER_QUALITY_SMALL", 
    "BOOSTER_USERNAME_BOOSTER_CREDITS", 
    "BOOSTER_USERNAME_BOOSTER_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_FL_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_REPAIR", 
    "BOOSTER_USERNAME_BOOSTER_XP", 
    "BOOSTER_USERNAME_ENUM", 
    "BROWSER_CUSTOMTITLE_ENUM", 
    "BROWSER_CUSTOMTITLE_FORT_CONGRATULATION", 
    "BROWSER_CUSTOMTITLE_FORT_OFFENSIVERESULT", 
    "BROWSER_DATAUNAVAILABLE_DESCRIPTION", 
    "BROWSER_DATAUNAVAILABLE_HEADER", 
    "BROWSER_WINDOW_TITLE", 
    "CAROUSELFILTER_IGR", 
    "CAROUSEL_TANK_FILTER_ALL", 
    "CAROUSEL_TANK_FILTER_ASSAULT", 
    "CAROUSEL_TANK_FILTER_AT_SPG", 
    "CAROUSEL_TANK_FILTER_BREAK", 
    "CAROUSEL_TANK_FILTER_CANINSTALLATTACHMENTS", 
    "CAROUSEL_TANK_FILTER_HEAVYTANK", 
    "CAROUSEL_TANK_FILTER_LIGHTTANK", 
    "CAROUSEL_TANK_FILTER_MEDIUMTANK", 
    "CAROUSEL_TANK_FILTER_OWN3DSTYLE", 
    "CAROUSEL_TANK_FILTER_READY", 
    "CAROUSEL_TANK_FILTER_SCOUT", 
    "CAROUSEL_TANK_FILTER_SNIPER", 
    "CAROUSEL_TANK_FILTER_SPG", 
    "CAROUSEL_TANK_FILTER_SUPPORT", 
    "CAROUSEL_TANK_FILTER_UNIVERSAL", 
    "CENTERISAVAILABLE", 
    "CENTERISUNAVAILABLE", 
    "CLASSES_ANYTYPE", 
    "CLASSES_AT_SPG", 
    "CLASSES_HEAVYTANK", 
    "CLASSES_LIGHTTANK", 
    "CLASSES_MEDIUMTANK", 
    "CLASSES_SHORT_ALLIANCE_FRANCE", 
    "CLASSES_SHORT_ALLIANCE_GERMANY", 
    "CLASSES_SHORT_ALLIANCE_USA", 
    "CLASSES_SHORT_ALLIANCE_USSR", 
    "CLASSES_SHORT_AT_SPG", 
    "CLASSES_SHORT_ENUM", 
    "CLASSES_SHORT_HEAVYTANK", 
    "CLASSES_SHORT_LIGHTTANK", 
    "CLASSES_SHORT_MEDIUMTANK", 
    "CLASSES_SHORT_SPG", 
    "CLASSES_SPG", 
    "COMMON_PREMIUMBUY", 
    "COMMON_PREMIUMCONTINUE", 
    "CONTEXTMENU_ACCEPTINVITATIONTOSQUAD", 
    "CONTEXTMENU_ADDTOFRIENDS", 
    "CONTEXTMENU_ADDTOIGNORED", 
    "CONTEXTMENU_APPEAL", 
    "CONTEXTMENU_ASSIGNOFFICER", 
    "CONTEXTMENU_ASSIGNPRIVATE", 
    "CONTEXTMENU_BOT", 
    "CONTEXTMENU_BOTNOACTIONS", 
    "CONTEXTMENU_BUY", 
    "CONTEXTMENU_BUYANDEQUIP", 
    "CONTEXTMENU_BUYORTRADEIN", 
    "CONTEXTMENU_CANCELBUY", 
    "CONTEXTMENU_CLANINFO", 
    "CONTEXTMENU_COMMENDBACK", 
    "CONTEXTMENU_COMMENDFIRST", 
    "CONTEXTMENU_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_view.OnceOnlyHints

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "ACCOUNT_BUTTON_HINT", 
    "ACHIEVEMENTS_HANGAR_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT_SMALL", 
    "AMMUNITION_FILTER_HINT", 
    "ANIMATED_DOGTAG_HANGAR_HINT", 
    "ANIMATED_DOGTAG_PROFILE_HINT", 
    "BADGE_PAGE_NEW_SUFFIX_BADGE_HINT", 
    "BATTLE_MATTERS_ENTRY_POINT_BUTTON_HINT", 
    "BATTLE_MATTERS_FIGHT_BUTTON_HINT", 
    "BATTLE_ROYALE_DYNAMIC_PLATOON_SUB_MODE_HINT", 
    "BATTLE_SESSION_UP_BUTTON_TOURNAMENT_HINT", 
    "BLUEPRINTS_RESEARCH_BUTTON_HINT", 
    "BLUEPRINTS_RESEARCH_CONVERT_BUTTON_HINT", 
    "BLUEPRINTS_SWITCHBUTTON_HINT", 
    "BLUEPRINTS_TECHTREE_CONVERT_BUTTON_HINT", 
    "BLUEPRINT_SCREEN_CONVERT_FRAGMENT_HINT", 
    "C11N_AUTOPROLONGATION_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_BUTTON_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_BUTTON_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_HINT", 
    "C11N_VEHICLE_LIST_HINT", 
    "COMPARE_MODIFICATIONS_PANEL_HINT", 
    "COMPARE_SPECIALIZATION_BUTTON_HINT", 
    "CREW_BOOKS_MENTORING_LICENSE_HINT", 
    "CREW_BOOKS_POST_PROGRESSION_HINT", 
    "CREW_OPERATION_BTN_HINT", 
    "CUSTOMIZATION_SLOTS_HINT", 
    "DOGTAG_HANGAR_HINT", 
    "DOGTAG_PROFILE_HINT", 
    "EPIC_RESERVES_SLOT_HINT", 
    "FALLOUT_QUESTS_TAB", 
    "FL_SCENARIO_HINT", 
    "FL_SCENARIO_HINT_SMALL", 
    "HANGAR_HAVE_NEW_BADGE_HINT", 
    "HANGAR_HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HANGAR_MANUAL_HINT", 
    "HAVE_NEW_BADGE_HINT", 
    "HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HERO_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "HOLD_SHEET_HINT", 
    "MAPS_TRAINING_NEWBIE_HINT", 
    "MODERNIZED_SETUP_TAB_HINT", 
    "MODE_SELECTOR_WIDGETS_BTN_HINT", 
    "NEW_C11N_SECTION_HINT", 
    "OPT_DEV_DRAG_AND_DROP_HINT", 
    "PAUSE_HINT", 
    "PERSONAL_TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "PLATOON_BTN_HINT", 
    "RESEARCH_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "SESSION_STATS_OPEN_BTN_HINT", 
    "SESSION_STATS_SETTINGS_BTN_HINT", 
    "SHOP_TRADE_IN_HINT", 
    "SOUND_BUTTONEX_HINT", 
    "SUMMARY_CUSTOMIZATION_BUTTON_HINT", 
    "SWITCH_EQUIPMENT_AUXILIARY_LOADOUT_HINT", 
    "SWITCH_EQUIPMENT_ESSENTIALS_LOADOUT_HINT", 
    "TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VDAY_DIFFICULTY_HINT", 
    "VEHICLE_C11N_FILTER_HINT", 
    "VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VEHICLE_PREVIEW_MODULES_BUTTON_HINT", 
    "VEHICLE_PREVIEW_POST_PROGRESSION_BUTTON_HINT", 
    "VEH_COMPARE_CONFIG_HINT", 
    "WOTPLUS_HANGAR_HINT", 
    "WOTPLUS_PROFILE_HINT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.QuestCardSections

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ID", 
    "LESSON_ID", 
    "SWF_PATH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.QuestCardSections._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.QuestCardSections"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.State

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DONE", 
    "INPROGRESS", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.State._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.State"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.VIEW_ALIAS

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ViewFlags"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_view.ViewStatus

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.WindowStatus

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

### gui.impl.lobby.battle_matters.battle_matters_main_view._logger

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.battle_matters.battle_matters_main_view.battleMattersSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewardType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.bonusesSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### gui.impl.lobby.battle_matters.battle_matters_main_view.g_clanCache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.getBattleMattersBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_view.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Timers and Scheduling

### gui.impl.lobby.battle_matters.battle_matters_main_view.packMissionsBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_view.showBattleMattersMainReward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_view.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

## Relationships

- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView.onStateChanged (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView.onPreview (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView.onClose (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView._BattleMattersMainRewardView__update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView.onBack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainRewardView._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__onSelectDelayedReward (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__isRegularQuestCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__getMissionPage (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__onShowManualForQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__updateQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__readXML (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__saveLastSeenProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__updateQuestProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__getCurrentQuestIdx (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__getBattleMattersData (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__updateLastSeenProgressForQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__createQuestModel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__onAnimForQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__createQuestProgressModel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__updateCompensationQuestStatus (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__onShowManual (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainView._BattleMattersMainView__onShowMainReward (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController.getView (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController.getNewContentCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController.isActivated (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController.show (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IManualController.pageFilter (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.State - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.State - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.State._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.impl.lobby.battle_matters.battle_matters_main_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersRewardsViewWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent - **INHERITS** -> gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent - **INHERITS** -> gui.Scaleform.daapi.view.meta.BattleMattersViewMeta.BattleMattersViewMeta (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent._BattleMattersMissionComponent__onStateChanged (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent._makeInjectView (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent._onPopulate (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent.updateState (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent.markVisited (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent.isVehicleSelectionShown (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent._BattleMattersMissionComponent__checkHint (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent._onViewReady (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent._addInjectContentListeners (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent._destroy (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent._removeInjectContentListeners (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMissionComponent._getComponentClass (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersPausedView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersPausedView - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersPausedView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersPausedView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersPausedView._BattleMattersPausedView__onStateChanged (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersPausedView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersPausedView._BattleMattersPausedView__gotoHangar (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersPausedView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersPausedView._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersTokenTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersTokenTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersTokenTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersTokenTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersTokenTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestCardSections - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestCardSections - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestCardSections._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor - **INHERITS** -> gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor.registerFlashComponent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor.unregisterFlashComponent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor._injectView (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor._onPopulate (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor._destroyInjected (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor._populate (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor._dispose (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor._makeInjectView (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor.getInjectView (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor._addInjectContentListeners (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor.isFlashComponentRegistered (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor._removeInjectContentListeners (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.InjectComponentAdaptor._createInjectView (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.MissionsViewBaseMeta.MissionsViewBaseMeta (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersViewMeta - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersViewMeta.as_setPlaceIdS (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersViewMeta - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersViewMeta.as_hideViewS (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersViewMeta - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersViewMeta.as_showViewS (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel.getQuestIdx (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IntermediateQuestModel.setQuestIdx (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__resetFilters (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView._update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView.onCompareVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView._selectableBonusManager (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__nationFit (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__typeFit (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView.onShowVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView.onResetFilter (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView.onUpdateFilter (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView._updateVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__isFilterEmpty (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView.handleOnStateChanged (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersVehicleSelectionView._BattleMattersVehicleSelectionView__getIdByCD (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.header_level (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.browser_customtitle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.nations (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.tank_params (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.datetime_months_full (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.contextmenu (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.tankmen (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.internetProviderTariff (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.denunciation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.datetime_months (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.classesShort (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.loading_battletypes (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.internetProviderName (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.levels_roman (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.levels (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.datetime_months_short (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.header_vehicletype (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.MENU - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.OnceOnlyHints - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_main_view - **IMPORTS** -> resource_helper (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel.getState (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel.setMaxProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel.getHasManualPage (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel.setHasAnimation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel.getCondition (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel.getHasAnimation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel.setLastSeenProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel.setState (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel.setCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel.setNumber (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel.getNumber (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel.getMaxProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel.setHasManualPage (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel.getCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel.getLastSeenProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel.setCondition (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.QuestViewModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainViewModel.getQuestsType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainViewModel.getQuestProgressType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainViewModel.questProgress (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainViewModel.setIsRewardsViewOpen (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainViewModel.getQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainViewModel.setQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_view.BattleMattersMainViewModel.getIsRewardsViewOpen (Runtime class dictionary)