# gui.impl.lobby.daily_experience.daily_experience_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.daily_experience.daily_experience_view
- **Objects:** 176
- **Updated:** 2026-12-02 11:11:43

## Objects

### gui.impl.lobby.daily_experience.daily_experience_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/daily_experience/daily_experience_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "DailyExperienceView", 
    "DailyExperienceViewModel", 
    "IGameSessionController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWotPlusController", 
    "PREMIUM_TYPE", 
    "PremiumConfigs", 
    "RS_TIER", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "WotPlusInfoPageSource", 
    "dependency", 
    "g_playerEvents", 
    "getAdditionalXPPromoData", 
    "getBuyPremiumUrl", 
    "getWotPlusShopUrl", 
    "renewableSubscriptionsConfigSchema", 
    "showShop", 
    "showTankPremiumAboutPage", 
    "showWotPlusInfoPage", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_DailyExperienceView__gameSession", 
    "_DailyExperienceView__itemsCache", 
    "_DailyExperienceView__lobbyContext", 
    "_DailyExperienceView__onClose", 
    "_DailyExperienceView__onServerSettingsChange", 
    "_DailyExperienceView__onWotPlusChange", 
    "_DailyExperienceView__onWotPlusDetailsBtnClick", 
    "_DailyExperienceView__onWotPlusSubscribeBtnClick", 
    "_DailyExperienceView__onWotPremiumDetailsBtnClick", 
    "_DailyExperienceView__onWotPremiumUpgradeBtnClick", 
    "_DailyExperienceView__updateViewModel", 
    "_DailyExperienceView__wotPlusController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getCallbacks", 
    "_getEvents", 
    "_initialize", 
    "_onConfigModelUpdated", 
    "_onPremiumNotify", 
    "_onStatsUpdated", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._DailyExperienceView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._DailyExperienceView__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._DailyExperienceView__onWotPlusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._DailyExperienceView__onWotPlusDetailsBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._DailyExperienceView__onWotPlusSubscribeBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._DailyExperienceView__onWotPremiumDetailsBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._DailyExperienceView__onWotPremiumUpgradeBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._DailyExperienceView__updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._onPremiumNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Store and Purchases

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._onStatsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_initialize", 
    "getIsWotPlus", 
    "getIsWotPlusBonusEnabled", 
    "getIsWotPremium", 
    "getLeftBonusCount", 
    "getMultiplier", 
    "getTotalBonusCount", 
    "getWotPlusMaxApplications", 
    "getWotPremiumMaxApplications", 
    "onBackButtonClick", 
    "onWotPlusDetailsButtonClick", 
    "onWotPlusSubscribeButtonClick", 
    "onWotPremiumDetailsButtonClick", 
    "onWotPremiumUpgradeButtonClick", 
    "setIsWotPlus", 
    "setIsWotPlusBonusEnabled", 
    "setIsWotPremium", 
    "setLeftBonusCount", 
    "setMultiplier", 
    "setTotalBonusCount", 
    "setWotPlusMaxApplications", 
    "setWotPremiumMaxApplications"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.getIsWotPlus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.getIsWotPlusBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.getIsWotPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.getLeftBonusCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.getMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.getTotalBonusCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.getWotPlusMaxApplications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.getWotPremiumMaxApplications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.setIsWotPlus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.setIsWotPlusBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.setIsWotPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.setLeftBonusCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.setMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.setTotalBonusCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.setWotPlusMaxApplications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.setWotPremiumMaxApplications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.PREMIUM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.daily_experience.daily_experience_view.PREMIUM_TYPE.activePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, premMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.PREMIUM_TYPE"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.daily_experience.daily_experience_view.PREMIUM_TYPE.initialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.PREMIUM_TYPE"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.daily_experience.daily_experience_view.PremiumConfigs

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

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Store and Purchases

### gui.impl.lobby.daily_experience.daily_experience_view.RS_TIER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tier

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ViewFlags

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ViewFlags"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl"
}

### gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl"
}

### gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.daily_experience.daily_experience_view.WotPlusInfoPageSource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "GOLD_RESERVES", 
    "REWARD_SCREEN", 
    "SHOP", 
    "SUBSCRIPTION_PAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.WotPlusInfoPageSource._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.daily_experience_view.WotPlusInfoPageSource"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.g_playerEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.getAdditionalXPPromoData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.daily_experience.daily_experience_view.getBuyPremiumUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.daily_experience.daily_experience_view.getWotPlusShopUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.daily_experience.daily_experience_view.renewableSubscriptionsConfigSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.daily_experience.daily_experience_view.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.daily_experience.daily_experience_view.showTankPremiumAboutPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (alias=overlayBrowserView)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.daily_experience.daily_experience_view.showWotPlusInfoPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- gui.impl.lobby.daily_experience.daily_experience_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.daily_experience.daily_experience_view - **EXPOSES_RUNTIME_INSTANCE** -> renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.setWotPlusMaxApplications (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.setIsWotPremium (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.setWotPremiumMaxApplications (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.getTotalBonusCount (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.getWotPremiumMaxApplications (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.getIsWotPremium (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.getLeftBonusCount (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.getWotPlusMaxApplications (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.getMultiplier (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.setIsWotPlusBonusEnabled (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.setIsWotPlus (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.setMultiplier (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.setLeftBonusCount (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.getIsWotPlusBonusEnabled (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.setTotalBonusCount (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceViewModel.getIsWotPlus (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.WotPlusInfoPageSource - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.daily_experience.daily_experience_view.WotPlusInfoPageSource - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.WotPlusInfoPageSource._member_type_ (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView - **DECLARES_PROPERTY** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView.viewModel (Runtime property descriptor)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._DailyExperienceView__onWotPlusDetailsBtnClick (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._DailyExperienceView__onWotPremiumUpgradeBtnClick (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._getEvents (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._DailyExperienceView__onWotPlusChange (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._DailyExperienceView__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._DailyExperienceView__onWotPlusSubscribeBtnClick (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._onPremiumNotify (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._initialize (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._DailyExperienceView__updateViewModel (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._onStatsUpdated (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._DailyExperienceView__onClose (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.DailyExperienceView._DailyExperienceView__onWotPremiumDetailsBtnClick (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.PremiumConfigs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.daily_experience.daily_experience_view.IGameSessionController.isAdult (Runtime property descriptor)
- gui.impl.lobby.daily_experience.daily_experience_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.daily_experience.daily_experience_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.daily_experience.daily_experience_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.daily_experience_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)