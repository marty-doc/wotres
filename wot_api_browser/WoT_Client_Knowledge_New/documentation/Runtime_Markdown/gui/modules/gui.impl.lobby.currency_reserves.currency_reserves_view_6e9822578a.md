# gui.impl.lobby.currency_reserves.currency_reserves_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.currency_reserves.currency_reserves_view
- **Objects:** 193
- **Updated:** 2026-12-02 11:11:41

## Objects

### gui.impl.lobby.currency_reserves.currency_reserves_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/currency_reserves/currency_reserves_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "CREDITS_THRESHOLD", 
    "CREDITS_VALUE_KEY", 
    "CurrencyEnum", 
    "CurrencyReservesView", 
    "CurrencyReservesViewModel", 
    "FREE_XP_THRESHOLD", 
    "FREE_XP_VALUE_KEY", 
    "IGameSessionController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWotPlusController", 
    "PREMIUM_TYPE", 
    "PiggyBankConstants", 
    "PremiumConfigs", 
    "RS_TIER", 
    "ReservesKeys", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "WotPlusInfoPageSource", 
    "WotPlusReservesLogger", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "getBuyPremiumUrl", 
    "getDeltaTimeHelper", 
    "getFreeXpEarningVehicles", 
    "getLobbyStateMachine", 
    "getMaxGoldReserveCapacityFromAllTiers", 
    "getWotPlusShopUrl", 
    "logging", 
    "renewableSubscriptionsConfigSchema", 
    "serverSettingsChangeListener", 
    "showShop", 
    "showTankPremiumAboutPage", 
    "showWotPlusInfoPage", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CREDITS_THRESHOLD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

creditsThreshold

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### gui.impl.lobby.currency_reserves.currency_reserves_view.CREDITS_VALUE_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

credits

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CREDITS", 
    "FREEXP", 
    "GOLD", 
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

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyEnum"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_CurrencyReservesView__onVehiclesSyncCompleted", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_gameSession", 
    "_getCallbacks", 
    "_getEvents", 
    "_initialize", 
    "_isPremiumPlusActive", 
    "_itemsCache", 
    "_lobbyContext", 
    "_onClose", 
    "_onConfigModelUpdated", 
    "_onCreditReserveActionButtonClick", 
    "_onCreditReserveInfoButtonClick", 
    "_onGoldReserveActionButtonClick", 
    "_onGoldReserveInfoButtonClick", 
    "_onLoading", 
    "_onPiggyBankChanged", 
    "_onPremiumNotify", 
    "_onServerSettingsChange", 
    "_onWotPlusDataChanged", 
    "_updateCreditReserve", 
    "_updateFreeXpReserve", 
    "_updateGoldReserve", 
    "_updateTimeToOpen", 
    "_wotPlusCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._CurrencyReservesView__onVehiclesSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._isPremiumPlusActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onCreditReserveActionButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onCreditReserveInfoButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onGoldReserveActionButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onGoldReserveInfoButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onPiggyBankChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onPremiumNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Store and Purchases

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onWotPlusDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._updateCreditReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._updateFreeXpReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._updateGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._updateTimeToOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "creditReserve", 
    "freeXpReserve", 
    "getCreditReserveType", 
    "getFreeXpReserveType", 
    "getGoldReserveType", 
    "getTimeToOpen", 
    "goldReserve", 
    "onClose", 
    "setTimeToOpen"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.creditReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.freeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.getCreditReserveType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.getFreeXpReserveType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.getGoldReserveType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.getTimeToOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.goldReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.setTimeToOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.FREE_XP_THRESHOLD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

freeXpThreshold

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.FREE_XP_VALUE_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

freeXP

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController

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

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache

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

### gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext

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

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController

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

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.PREMIUM_TYPE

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

### gui.impl.lobby.currency_reserves.currency_reserves_view.PREMIUM_TYPE.activePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, premMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.PREMIUM_TYPE"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.currency_reserves.currency_reserves_view.PREMIUM_TYPE.initialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.PREMIUM_TYPE"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.currency_reserves.currency_reserves_view.PiggyBankConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FREE_XP_MAX_AMOUNT", 
    "MAX_AMOUNT", 
    "OPEN_SOON_THRESHOLD_DEFAULT", 
    "PIGGY_BANK", 
    "SMASH_MAX_DELAY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.PremiumConfigs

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

### gui.impl.lobby.currency_reserves.currency_reserves_view.RS_TIER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tier

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ReservesKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CREDITS_ACTIVATE", 
    "CREDITS_INFO", 
    "GOLD_ACTIVATE", 
    "GOLD_INFO", 
    "INFO_TOOLTIP", 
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

### gui.impl.lobby.currency_reserves.currency_reserves_view.ReservesKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ReservesKeys"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.VIEW_ALIAS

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewFlags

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

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewFlags"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl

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

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl"
}

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings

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

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusInfoPageSource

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

### gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusInfoPageSource._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusInfoPageSource"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusReservesLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "logClickEvent", 
    "onViewFinalize"
  ], 
  "bases": [
    "uilogging.wot_plus.loggers.WotPlusViewCloseLogger", 
    "uilogging.wot_plus.loggers.SubscriptionsStateMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusReservesLogger.logClickEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusReservesLogger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusReservesLogger.onViewFinalize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusReservesLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view._logger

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

### gui.impl.lobby.currency_reserves.currency_reserves_view.g_playerEvents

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

### gui.impl.lobby.currency_reserves.currency_reserves_view.getBuyPremiumUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.currency_reserves.currency_reserves_view.getDeltaTimeHelper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.getFreeXpEarningVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.currency_reserves.currency_reserves_view.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.getMaxGoldReserveCapacityFromAllTiers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.getWotPlusShopUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.currency_reserves.currency_reserves_view.renewableSubscriptionsConfigSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.currency_reserves.currency_reserves_view.serverSettingsChangeListener

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*configKeys)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.currency_reserves.currency_reserves_view.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.currency_reserves.currency_reserves_view.showTankPremiumAboutPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (alias=overlayBrowserView)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.currency_reserves.currency_reserves_view.showWotPlusInfoPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onGoldReserveInfoButtonClick (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._finalize (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onPiggyBankChanged (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView.viewModel (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onClose (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._getEvents (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._updateTimeToOpen (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._updateCreditReserve (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._CurrencyReservesView__onVehiclesSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._isPremiumPlusActive (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._updateFreeXpReserve (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onLoading (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onPremiumNotify (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._initialize (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onWotPlusDataChanged (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onCreditReserveActionButtonClick (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._updateGoldReserve (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onGoldReserveActionButtonClick (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesView._onCreditReserveInfoButtonClick (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view - **EXPOSES_RUNTIME_INSTANCE** -> renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- gui.impl.lobby.currency_reserves.currency_reserves_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ReservesKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ReservesKeys - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ReservesKeys._member_type_ (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.currency_reserves.currency_reserves_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusReservesLogger - **INHERITS** -> uilogging.wot_plus.loggers.WotPlusViewCloseLogger (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusReservesLogger - **INHERITS** -> uilogging.wot_plus.loggers.SubscriptionsStateMixin (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusReservesLogger - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusReservesLogger.onViewFinalize (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusReservesLogger - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusReservesLogger.logClickEvent (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves.currency_reserves_view.PremiumConfigs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyEnum - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IGameSessionController.isAdult (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusInfoPageSource - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusInfoPageSource - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.WotPlusInfoPageSource._member_type_ (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.PiggyBankConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.getCreditReserveType (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.creditReserve (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.getTimeToOpen (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.setTimeToOpen (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.freeXpReserve (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.goldReserve (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.getFreeXpReserveType (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.CurrencyReservesViewModel.getGoldReserveType (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.currency_reserves_view.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)