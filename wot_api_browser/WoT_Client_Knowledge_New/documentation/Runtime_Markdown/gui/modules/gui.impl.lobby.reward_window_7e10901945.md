# gui.impl.lobby.reward_window

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.reward_window
- **Objects:** 195
- **Updated:** 2026-12-02 11:13:12

## Objects

### gui.impl.lobby.reward_window

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/reward_window.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "AnniversaryAwardComposer", 
    "BASE_EVENT_NAME", 
    "BackportTooltipWindow", 
    "BaseRewardWindowContent", 
    "Currency", 
    "CurtailingAwardsComposer", 
    "DynamicRewardWindow", 
    "DynamicRewardWindowContent", 
    "GiveAwayRewardWindow", 
    "GiveAwayRewardWindowContent", 
    "IAppLoader", 
    "LobbyNotificationWindow", 
    "PackRentVehiclesAwardComposer", 
    "PlayerSubscriptionRewardWindowView", 
    "QuestRewardWindowContent", 
    "R", 
    "RewardRendererModel", 
    "RewardWindow", 
    "RewardWindowBase", 
    "RewardWindowContentModel", 
    "SubscriptionRewardViewModel", 
    "TooltipData", 
    "TwitchRewardWindow", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewKey", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowLayer", 
    "WindowView", 
    "_ADDITIONAL_AWARDS_COUNT", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getAnniversaryPacker", 
    "getDefaultAwardFormatter", 
    "getMissionInfoData", 
    "getNonQuestBonuses", 
    "getPackRentVehiclesAwardPacker", 
    "getTutorialBonuses", 
    "logging", 
    "showClanSupplyView"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.AnniversaryAwardComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_doCustomSort", 
    "getFormattedBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.AnniversaryAwardComposer._doCustomSort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.AnniversaryAwardComposer"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.AnniversaryAwardComposer.getFormattedBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.AnniversaryAwardComposer"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.BASE_EVENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

base

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.reward_window.BackportTooltipWindow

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.BaseRewardWindowContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_BONUSES_ORDER", 
    "_BaseRewardWindowContent__items", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_eventName", 
    "_getAwardComposer", 
    "_getBonuses", 
    "_getRewardRendererModelCls", 
    "_getRewardsModel", 
    "_initRewardsList", 
    "_initTooltip", 
    "_initialize", 
    "_keySortOrder", 
    "_setBonusModel", 
    "_setShowRewards", 
    "_setTitles", 
    "createToolTip", 
    "handleGoToButton", 
    "handleNextButton", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.BaseRewardWindowContent._getAwardComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.BaseRewardWindowContent._getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.BaseRewardWindowContent._getRewardRendererModelCls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.BaseRewardWindowContent._getRewardsModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.BaseRewardWindowContent._initRewardsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.BaseRewardWindowContent._initTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.BaseRewardWindowContent._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.BaseRewardWindowContent._keySortOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.BaseRewardWindowContent._setBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardTx, bonus, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.BaseRewardWindowContent._setShowRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.BaseRewardWindowContent._setTitles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.BaseRewardWindowContent.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.BaseRewardWindowContent.handleGoToButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.BaseRewardWindowContent.handleNextButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.BaseRewardWindowContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.BaseRewardWindowContent"
}

### gui.impl.lobby.reward_window.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### gui.impl.lobby.reward_window.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.Currency"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, Localization and Text

### gui.impl.lobby.reward_window.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.Currency"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### gui.impl.lobby.reward_window.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.Currency"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### gui.impl.lobby.reward_window.CurtailingAwardsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getShortBonusesData", 
    "_isMergeAllow", 
    "_packBonus", 
    "_packBonuses", 
    "_packMergedBonuses", 
    "getShortBonusesData"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.QuestsBonusComposer"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.CurtailingAwardsComposer._getShortBonusesData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.CurtailingAwardsComposer"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.CurtailingAwardsComposer._isMergeAllow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.CurtailingAwardsComposer"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.CurtailingAwardsComposer._packBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.CurtailingAwardsComposer"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.CurtailingAwardsComposer._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preformattedBonuses, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.CurtailingAwardsComposer"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.CurtailingAwardsComposer._packMergedBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.CurtailingAwardsComposer"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.CurtailingAwardsComposer.getShortBonusesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.CurtailingAwardsComposer"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.DynamicRewardWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_eventName", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.lobby.reward_window.RewardWindowBase"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.DynamicRewardWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.DynamicRewardWindow"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.DynamicRewardWindowContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_BONUSES_ORDER", 
    "_DynamicRewardWindowContent__bonuses", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getBonuses", 
    "handleGoToButton", 
    "handleNextButton"
  ], 
  "bases": [
    "gui.impl.lobby.reward_window.BaseRewardWindowContent"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.DynamicRewardWindowContent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.DynamicRewardWindowContent"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.DynamicRewardWindowContent._getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.DynamicRewardWindowContent"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.DynamicRewardWindowContent.handleGoToButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.DynamicRewardWindowContent"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.DynamicRewardWindowContent.handleNextButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.DynamicRewardWindowContent"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.GiveAwayRewardWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize"
  ], 
  "bases": [
    "gui.impl.lobby.reward_window.RewardWindowBase"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.GiveAwayRewardWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.GiveAwayRewardWindow"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.GiveAwayRewardWindowContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BONUSES_ORDER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getAwardComposer", 
    "handleNextButton"
  ], 
  "bases": [
    "gui.impl.lobby.reward_window.QuestRewardWindowContent"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.GiveAwayRewardWindowContent._getAwardComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.GiveAwayRewardWindowContent"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.GiveAwayRewardWindowContent.handleNextButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.GiveAwayRewardWindowContent"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.reward_window.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.reward_window.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.LobbyNotificationWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_LobbyNotificationWindow__appLoader", 
    "_LobbyNotificationWindow__initialParent", 
    "_getParent", 
    "load"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### gui.impl.lobby.reward_window.LobbyNotificationWindow._getParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent, content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.LobbyNotificationWindow"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### gui.impl.lobby.reward_window.LobbyNotificationWindow.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.LobbyNotificationWindow"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### gui.impl.lobby.reward_window.PackRentVehiclesAwardComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.reward_window.PackRentVehiclesAwardComposer._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preformattedBonuses, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.PackRentVehiclesAwardComposer"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_BONUSES_ORDER", 
    "_PlayerSubscriptionRewardWindowView__getOffer", 
    "_PlayerSubscriptionRewardWindowView__getPackerMap", 
    "_PlayerSubscriptionRewardWindowView__keySortOrder", 
    "_PlayerSubscriptionRewardWindowView__onChoseButtonClick", 
    "_PlayerSubscriptionRewardWindowView__onCloseButtonClick", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getBonuses", 
    "_getEvents", 
    "_initRewardsList", 
    "_initialize", 
    "_offersProvider", 
    "_setMainRewards", 
    "_setTitles", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__getPackerMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__keySortOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__onChoseButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__onCloseButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._initRewardsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._setMainRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._setTitles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.reward_window.QuestRewardWindowContent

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
    "_getAwardComposer", 
    "_getBonuses", 
    "_quest", 
    "_vehicles"
  ], 
  "bases": [
    "gui.impl.lobby.reward_window.BaseRewardWindowContent"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.reward_window.QuestRewardWindowContent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.QuestRewardWindowContent"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.reward_window.QuestRewardWindowContent._getAwardComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.QuestRewardWindowContent"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.reward_window.QuestRewardWindowContent._getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.QuestRewardWindowContent"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.reward_window.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.reward_window.RewardRendererModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getHasCompensation", 
    "getHighlightType", 
    "getIcon", 
    "getIconSize", 
    "getLabelAlign", 
    "getLabelStr", 
    "getOverlayType", 
    "getTooltipId", 
    "setHasCompensation", 
    "setHighlightType", 
    "setIcon", 
    "setIconSize", 
    "setLabelAlign", 
    "setLabelStr", 
    "setOverlayType", 
    "setTooltipId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardRendererModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardRendererModel.getHasCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardRendererModel.getHighlightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardRendererModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardRendererModel.getIconSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardRendererModel.getLabelAlign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardRendererModel.getLabelStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardRendererModel.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardRendererModel.getTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardRendererModel.setHasCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardRendererModel.setHighlightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardRendererModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardRendererModel.setIconSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardRendererModel.setLabelAlign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardRendererModel.setLabelStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardRendererModel.setOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardRendererModel.setTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardRendererModel"
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.reward_window.RewardWindowBase"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardWindowBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_finalize", 
    "_initialize", 
    "_onConfirmBtnClicked", 
    "_onDecoratorReady", 
    "_onSecondBtnClicked", 
    "appLoader"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardWindowBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardWindowBase._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardWindowBase._onConfirmBtnClicked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardWindowBase._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Python API and Object Model

### gui.impl.lobby.reward_window.RewardWindowBase._onSecondBtnClicked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardWindowContentModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getEventName", 
    "getRewardsListType", 
    "getShowRewards", 
    "onConfirmBtnClicked", 
    "onHyperLinkClicked", 
    "onSecondBtnClicked", 
    "rewardsList", 
    "setEventName", 
    "setShowRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardWindowContentModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardWindowContentModel.getEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.reward_window.RewardWindowContentModel.getRewardsListType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardWindowContentModel.getShowRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardWindowContentModel.rewardsList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.RewardWindowContentModel.setEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.reward_window.RewardWindowContentModel.setShowRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.RewardWindowContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getDescText", 
    "getHasSelectiveRewards", 
    "getMainRewards", 
    "getMainRewardsType", 
    "getRewards", 
    "getRewardsType", 
    "getSubscriptionTitle", 
    "onChooseButtonClick", 
    "onCloseButtonClick", 
    "setDescText", 
    "setHasSelectiveRewards", 
    "setMainRewards", 
    "setRewards", 
    "setSubscriptionTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel"
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getDescText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel"
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getHasSelectiveRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel"
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getMainRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel"
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getMainRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel"
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel"
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel"
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getSubscriptionTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel"
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.setDescText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel"
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.setHasSelectiveRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel"
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.setMainRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel"
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel"
}

### gui.impl.lobby.reward_window.SubscriptionRewardViewModel.setSubscriptionTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.SubscriptionRewardViewModel"
}

### gui.impl.lobby.reward_window.TooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.TwitchRewardWindow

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.VIEW_ALIAS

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

### gui.impl.lobby.reward_window.ViewFlags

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

### gui.impl.lobby.reward_window.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.ViewFlags"
}

### gui.impl.lobby.reward_window.ViewImpl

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

### gui.impl.lobby.reward_window.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl"
}

### gui.impl.lobby.reward_window.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl"
}

### gui.impl.lobby.reward_window.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl"
}

### gui.impl.lobby.reward_window.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl"
}

### gui.impl.lobby.reward_window.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl"
}

### gui.impl.lobby.reward_window.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl"
}

### gui.impl.lobby.reward_window.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl"
}

### gui.impl.lobby.reward_window.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl"
}

### gui.impl.lobby.reward_window.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl"
}

### gui.impl.lobby.reward_window.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl"
}

### gui.impl.lobby.reward_window.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl"
}

### gui.impl.lobby.reward_window.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl"
}

### gui.impl.lobby.reward_window.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl"
}

### gui.impl.lobby.reward_window.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.ViewImpl"
}

### gui.impl.lobby.reward_window.ViewKey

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

### gui.impl.lobby.reward_window.ViewSettings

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

### gui.impl.lobby.reward_window.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.ViewSettings"
}

### gui.impl.lobby.reward_window.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.reward_window.ViewSettings"
}

### gui.impl.lobby.reward_window.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.reward_window.ViewSettings"
}

### gui.impl.lobby.reward_window.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.reward_window.ViewSettings"
}

### gui.impl.lobby.reward_window.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.ViewSettings"
}

### gui.impl.lobby.reward_window.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.reward_window.ViewSettings"
}

### gui.impl.lobby.reward_window.WindowFlags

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.WindowImpl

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Python API and Object Model

### gui.impl.lobby.reward_window.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Python API and Object Model

### gui.impl.lobby.reward_window.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.reward_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.WindowImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.WindowView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View"
  ]
}

### gui.impl.lobby.reward_window.WindowView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.reward_window.WindowView"
}

### gui.impl.lobby.reward_window._ADDITIONAL_AWARDS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Progression and Economy

### gui.impl.lobby.reward_window.getAnniversaryPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.getDefaultAwardFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.getMissionInfoData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.reward_window.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.reward_window.getPackRentVehiclesAwardPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.reward_window.getTutorialBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.reward_window.showClanSupplyView

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.impl.lobby.reward_window.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.reward_window.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.reward_window.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.reward_window.RewardRendererModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardRendererModel.setLabelStr (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardRendererModel.setHasCompensation (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardRendererModel.getIconSize (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardRendererModel.getHasCompensation (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardRendererModel.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardRendererModel.getTooltipId (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardRendererModel.getLabelAlign (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardRendererModel.setOverlayType (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardRendererModel.setHighlightType (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardRendererModel.getHighlightType (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardRendererModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardRendererModel._initialize (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardRendererModel.setIconSize (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardRendererModel.getLabelStr (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardRendererModel.setTooltipId (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardRendererModel.setLabelAlign (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardRendererModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardRendererModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.reward_window.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.reward_window.Currency - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.reward_window.Currency - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.reward_window.Currency - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardWindow - **INHERITS** -> gui.impl.lobby.reward_window.RewardWindowBase (Runtime class __bases__)
- gui.impl.lobby.reward_window.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.reward_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.reward_window.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.reward_window.GiveAwayRewardWindowContent - **INHERITS** -> gui.impl.lobby.reward_window.QuestRewardWindowContent (Runtime class __bases__)
- gui.impl.lobby.reward_window.GiveAwayRewardWindowContent - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.GiveAwayRewardWindowContent.handleNextButton (Runtime class dictionary)
- gui.impl.lobby.reward_window.GiveAwayRewardWindowContent - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.GiveAwayRewardWindowContent._getAwardComposer (Runtime class dictionary)
- gui.impl.lobby.reward_window.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.reward_window - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.reward_window.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.reward_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.reward_window.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.reward_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.reward_window.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.reward_window.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.reward_window.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.reward_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.reward_window.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.reward_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.reward_window.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.reward_window.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.reward_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.reward_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.reward_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.reward_window.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.reward_window.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.reward_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.reward_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.reward_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.reward_window.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.reward_window.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.reward_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.reward_window.TwitchRewardWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- gui.impl.lobby.reward_window.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.reward_window.PackRentVehiclesAwardComposer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Runtime class __bases__)
- gui.impl.lobby.reward_window.PackRentVehiclesAwardComposer - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.PackRentVehiclesAwardComposer._packBonuses (Runtime class dictionary)
- gui.impl.lobby.reward_window.WindowView - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.reward_window.WindowView - **DECLARES_PROPERTY** -> gui.impl.lobby.reward_window.WindowView.viewModel (Runtime property descriptor)
- gui.impl.lobby.reward_window.DynamicRewardWindow - **INHERITS** -> gui.impl.lobby.reward_window.RewardWindowBase (Runtime class __bases__)
- gui.impl.lobby.reward_window.DynamicRewardWindow - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.DynamicRewardWindow._initialize (Runtime class dictionary)
- gui.impl.lobby.reward_window.GiveAwayRewardWindow - **INHERITS** -> gui.impl.lobby.reward_window.RewardWindowBase (Runtime class __bases__)
- gui.impl.lobby.reward_window.GiveAwayRewardWindow - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.GiveAwayRewardWindow._initialize (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.reward_window.BaseRewardWindowContent - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.BaseRewardWindowContent._keySortOrder (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent - **DECLARES_PROPERTY** -> gui.impl.lobby.reward_window.BaseRewardWindowContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.reward_window.BaseRewardWindowContent - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.BaseRewardWindowContent._setShowRewards (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.BaseRewardWindowContent._initTooltip (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.BaseRewardWindowContent.handleGoToButton (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.BaseRewardWindowContent._getRewardsModel (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.BaseRewardWindowContent.createToolTip (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.BaseRewardWindowContent._initialize (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.BaseRewardWindowContent._setTitles (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.BaseRewardWindowContent.handleNextButton (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.BaseRewardWindowContent._getAwardComposer (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.BaseRewardWindowContent._setBonusModel (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.BaseRewardWindowContent._getRewardRendererModelCls (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.BaseRewardWindowContent._getBonuses (Runtime class dictionary)
- gui.impl.lobby.reward_window.BaseRewardWindowContent - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.BaseRewardWindowContent._initRewardsList (Runtime class dictionary)
- gui.impl.lobby.reward_window - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.reward_window.DynamicRewardWindowContent - **INHERITS** -> gui.impl.lobby.reward_window.BaseRewardWindowContent (Runtime class __bases__)
- gui.impl.lobby.reward_window.DynamicRewardWindowContent - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.DynamicRewardWindowContent.handleGoToButton (Runtime class dictionary)
- gui.impl.lobby.reward_window.DynamicRewardWindowContent - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.DynamicRewardWindowContent._finalize (Runtime class dictionary)
- gui.impl.lobby.reward_window.DynamicRewardWindowContent - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.DynamicRewardWindowContent.handleNextButton (Runtime class dictionary)
- gui.impl.lobby.reward_window.DynamicRewardWindowContent - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.DynamicRewardWindowContent._getBonuses (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardWindowContentModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.reward_window.RewardWindowContentModel - **DECLARES_PROPERTY** -> gui.impl.lobby.reward_window.RewardWindowContentModel.rewardsList (Runtime property descriptor)
- gui.impl.lobby.reward_window.RewardWindowContentModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardWindowContentModel._initialize (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardWindowContentModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardWindowContentModel.setShowRewards (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardWindowContentModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardWindowContentModel.setEventName (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardWindowContentModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardWindowContentModel.getShowRewards (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardWindowContentModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardWindowContentModel.getEventName (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardWindowContentModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardWindowContentModel.getRewardsListType (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView - **DECLARES_PROPERTY** -> gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView.viewModel (Runtime property descriptor)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__onCloseButtonClick (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__keySortOrder (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._setTitles (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._getEvents (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__onChoseButtonClick (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._initialize (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__getOffer (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._initRewardsList (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._setMainRewards (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._getBonuses (Runtime class dictionary)
- gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__getPackerMap (Runtime class dictionary)
- gui.impl.lobby.reward_window.LobbyNotificationWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.impl.lobby.reward_window.LobbyNotificationWindow - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.LobbyNotificationWindow.load (Runtime class dictionary)
- gui.impl.lobby.reward_window.LobbyNotificationWindow - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.LobbyNotificationWindow._getParent (Runtime class dictionary)
- gui.impl.lobby.reward_window.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.reward_window.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.TooltipData._make (Runtime class dictionary)
- gui.impl.lobby.reward_window.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.reward_window.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.lobby.reward_window.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.TooltipData._asdict (Runtime class dictionary)
- gui.impl.lobby.reward_window.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.reward_window.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.lobby.reward_window.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.TooltipData._replace (Runtime class dictionary)
- gui.impl.lobby.reward_window.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.reward_window.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.lobby.reward_window.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.reward_window.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.lobby.reward_window.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.reward_window.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getHasSelectiveRewards (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getMainRewards (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.SubscriptionRewardViewModel.setDescText (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.SubscriptionRewardViewModel.setSubscriptionTitle (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getSubscriptionTitle (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.SubscriptionRewardViewModel.setMainRewards (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getDescText (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.SubscriptionRewardViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.SubscriptionRewardViewModel.setHasSelectiveRewards (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.SubscriptionRewardViewModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getMainRewardsType (Runtime class dictionary)
- gui.impl.lobby.reward_window.SubscriptionRewardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.SubscriptionRewardViewModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.reward_window.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.reward_window.AnniversaryAwardComposer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Runtime class __bases__)
- gui.impl.lobby.reward_window.AnniversaryAwardComposer - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.AnniversaryAwardComposer._doCustomSort (Runtime class dictionary)
- gui.impl.lobby.reward_window.AnniversaryAwardComposer - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.AnniversaryAwardComposer.getFormattedBonuses (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardWindowBase - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.reward_window.RewardWindowBase - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardWindowBase._finalize (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardWindowBase - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardWindowBase._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardWindowBase - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardWindowBase._initialize (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardWindowBase - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardWindowBase._onConfirmBtnClicked (Runtime class dictionary)
- gui.impl.lobby.reward_window.RewardWindowBase - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.RewardWindowBase._onSecondBtnClicked (Runtime class dictionary)
- gui.impl.lobby.reward_window.QuestRewardWindowContent - **INHERITS** -> gui.impl.lobby.reward_window.BaseRewardWindowContent (Runtime class __bases__)
- gui.impl.lobby.reward_window.QuestRewardWindowContent - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.QuestRewardWindowContent._finalize (Runtime class dictionary)
- gui.impl.lobby.reward_window.QuestRewardWindowContent - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.QuestRewardWindowContent._getBonuses (Runtime class dictionary)
- gui.impl.lobby.reward_window.QuestRewardWindowContent - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.QuestRewardWindowContent._getAwardComposer (Runtime class dictionary)
- gui.impl.lobby.reward_window.CurtailingAwardsComposer - **INHERITS** -> gui.server_events.awards_formatters.QuestsBonusComposer (Runtime class __bases__)
- gui.impl.lobby.reward_window.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.CurtailingAwardsComposer.getShortBonusesData (Runtime class dictionary)
- gui.impl.lobby.reward_window.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.CurtailingAwardsComposer._packMergedBonuses (Runtime class dictionary)
- gui.impl.lobby.reward_window.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.CurtailingAwardsComposer._packBonuses (Runtime class dictionary)
- gui.impl.lobby.reward_window.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.CurtailingAwardsComposer._isMergeAllow (Runtime class dictionary)
- gui.impl.lobby.reward_window.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.CurtailingAwardsComposer._getShortBonusesData (Runtime class dictionary)
- gui.impl.lobby.reward_window.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.CurtailingAwardsComposer._packBonus (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.reward_window.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.reward_window.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.reward_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.reward_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.reward_window.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.reward_window - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.reward_window.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)