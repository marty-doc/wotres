# gui.impl.lobby.clan_supply.pages.quests_page

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.impl.lobby.clan_supply.pages.quests_page
- **Objects:** 121
- **Updated:** 2026-12-02 11:11:04

## Objects

### gui.impl.lobby.clan_supply.pages.quests_page

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/clan_supply/pages/quests_page.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "BUBBLES_ALIAS", 
    "ClaimRewardsCtx", 
    "ConditionRuleType", 
    "ConditionSquadState", 
    "DataNames", 
    "DataQuestStatus", 
    "IClanNotificationController", 
    "IWebController", 
    "QuestCondition", 
    "QuestModel", 
    "QuestSquadState", 
    "QuestStatus", 
    "QuestsPage", 
    "R", 
    "SOUNDS", 
    "ScreenStatus", 
    "SimpleNotifier", 
    "SoundGroups", 
    "SubModelPresenter", 
    "SystemMessages", 
    "_ExistAlternativeConditionLocalizationKeys", 
    "_ExistAlternativeSquadStateLocalizationKeys", 
    "_ExistMainConditionLocalizationKeys", 
    "_ExistMainSquadStateLocalizationKeys", 
    "_QuestDataConditionToModelCondition", 
    "_QuestDataSquadStateToModelSquadState", 
    "_QuestDataStatusToModelStatus", 
    "_logger", 
    "adisp_process", 
    "backport", 
    "composeBonuses", 
    "createBackportTooltipDecorator", 
    "dependency", 
    "first", 
    "g_clanCache", 
    "getCurrencyReward", 
    "json", 
    "logging", 
    "nextTick", 
    "packBonusModelAndTooltipData", 
    "showStrongholds", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.BUBBLES_ALIAS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

clansupply_hangar_bubble

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.ClaimRewardsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.clan_supply.pages.quests_page.ClaimRewardsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.ClaimRewardsCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.ClaimRewardsCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.ClaimRewardsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.clan_supply.pages.quests_page.ConditionRuleType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "EXP", 
    "FRAGS", 
    "FULL_DAMAGE", 
    "WIN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.ConditionSquadState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "DETACHMENT", 
    "PLATOON", 
    "SOLO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.DataNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "PROGRESSION_PROGRESS", 
    "PROGRESSION_SETTINGS", 
    "QUESTS_INFO", 
    "QUESTS_INFO_POST"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.DataQuestStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "COMPLETE", 
    "INCOMPLETE", 
    "REWARD_AVAILABLE", 
    "REWARD_PENDING"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getCounters", 
    "resetCounters", 
    "setCounters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController.getCounters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController.resetCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController.setCounters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "EXP", 
    "FRAGS", 
    "FULL_DAMAGE", 
    "WIN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestCondition._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_initialize", 
    "getAlternativeCondition", 
    "getAlternativeSquadState", 
    "getConditionParams", 
    "getCurrentProgress", 
    "getLevel", 
    "getMainCondition", 
    "getMainSquadState", 
    "getRequiredProgress", 
    "getRewards", 
    "getRewardsType", 
    "getStatus", 
    "setAlternativeCondition", 
    "setAlternativeSquadState", 
    "setConditionParams", 
    "setCurrentProgress", 
    "setLevel", 
    "setMainCondition", 
    "setMainSquadState", 
    "setRequiredProgress", 
    "setRewards", 
    "setStatus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getAlternativeCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getAlternativeSquadState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getConditionParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getMainCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getMainSquadState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getRequiredProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setAlternativeCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setAlternativeSquadState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setConditionParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setMainCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setMainSquadState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setRequiredProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestSquadState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DETACHMENT", 
    "PLATOON", 
    "SOLO", 
    "SOLO_AND_PLATOON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestSquadState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestSquadState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "COMPLETE", 
    "DISABLED", 
    "IN_PROGRESS", 
    "REWARD_AVAILABLE", 
    "REWARD_PENDING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_QuestsPage__cachedQuestData", 
    "_QuestsPage__fillQuestModel", 
    "_QuestsPage__getConditionParams", 
    "_QuestsPage__getQuestSquadState", 
    "_QuestsPage__isPreviousRewardsEmpty", 
    "_QuestsPage__notificationCtrl", 
    "_QuestsPage__notifier", 
    "_QuestsPage__onClaimReward", 
    "_QuestsPage__onDataFailed", 
    "_QuestsPage__onDataReceived", 
    "_QuestsPage__onGoToClans", 
    "_QuestsPage__onRefresh", 
    "_QuestsPage__restartNotifier", 
    "_QuestsPage__tooltips", 
    "_QuestsPage__updateClanInfo", 
    "_QuestsPage__updateQuests", 
    "_QuestsPage__updateState", 
    "_QuestsPage__webController", 
    "_getCallbacks", 
    "_getEvents", 
    "createToolTip", 
    "finalize", 
    "getTooltipData", 
    "initialize", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__fillQuestModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questData, prevQuestData, screenStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__getConditionParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__getQuestSquadState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (conditionData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__isPreviousRewardsEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__onClaimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__onDataFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__onDataReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataName, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__onGoToClans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__onRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__restartNotifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeUntilUpdateState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__updateClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__updateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questsInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.SOUNDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ENTER_EVENT", 
    "EXIT_EVENT", 
    "STATE_HANGAR_FILTERED", 
    "STATE_HANGAR_FILTERED_OFF", 
    "STATE_HANGAR_FILTERED_ON", 
    "STATE_HANGAR_PLACE", 
    "STATE_HANGAR_PLACE_CLANS", 
    "STATE_HP_CLANS_INSIDE", 
    "STATE_HP_CLANS_INSIDE_MAIN", 
    "STATE_HP_CLANS_INSIDE_SUPPLY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.ScreenStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ERROR", 
    "IN_PROGRESS", 
    "PENDING", 
    "PLAYER_NOT_IN_CLAN", 
    "PREVIOUS_REWARDS", 
    "REWARD_AVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.ScreenStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.ScreenStatus"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SimpleNotifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.isLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.parentView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.impl.lobby.clan_supply.pages.quests_page.composeBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Python API and Object Model

### gui.impl.lobby.clan_supply.pages.quests_page.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.g_clanCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.getCurrencyReward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Timers and Scheduling

### gui.impl.lobby.clan_supply.pages.quests_page.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.clan_supply.pages.quests_page.showStrongholds

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url=, reloadView=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.impl.lobby.clan_supply.pages.quests_page.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.SimpleNotifier - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.ScreenStatus - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.ScreenStatus - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.ScreenStatus._member_type_ (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.invalidate (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.addListener (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getAccountProfile (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.requestUsers (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getClanCommonData (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.stop (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getClanDbID (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.isLoggedOn (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.fini (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.sendRequest (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.login (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.removeListener (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getLimits (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getClanDossier (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.resyncLogin (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getWebRequester (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.isStarted (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.start (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.init (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.changeState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getStateID (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.onStateUpdated (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestSquadState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestSquadState - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestSquadState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getStatus (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getConditionParams (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getMainSquadState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getAlternativeCondition (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setMainCondition (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getAlternativeSquadState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getRequiredProgress (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getMainCondition (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestModel._initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setAlternativeCondition (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setStatus (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setAlternativeSquadState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setConditionParams (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setRequiredProgress (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestModel - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestModel.setMainSquadState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.clan_supply.pages.quests_page.ClaimRewardsCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.ClaimRewardsCtx - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.ClaimRewardsCtx.getRequestType (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.ClaimRewardsCtx - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.ClaimRewardsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.DataQuestStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.pages.quests_page - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.pages.quests_page - **EXPOSES_RUNTIME_INSTANCE** -> gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.impl.lobby.clan_supply.pages.quests_page.SOUNDS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.pages.quests_page - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.pages.quests_page - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.pages.quests_page.ConditionRuleType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController.getCounters (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController.setCounters (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.IClanNotificationController.resetCounters (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.DataNames - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page - **IMPORTS** -> json (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestCondition - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestCondition - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestCondition._member_type_ (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.ConditionSquadState - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.pages.quests_page - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage.viewModel (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__getQuestSquadState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__onClaimReward (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._getEvents (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage.initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__onGoToClans (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__onDataReceived (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__updateClanInfo (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__restartNotifier (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage.finalize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__updateState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage.createToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__updateQuests (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__fillQuestModel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__getConditionParams (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__onDataFailed (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__onRefresh (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestsPage._QuestsPage__isPreviousRewardsEmpty (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestStatus - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.quests_page.QuestStatus - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.pages.quests_page.QuestStatus._member_type_ (Runtime class dictionary)