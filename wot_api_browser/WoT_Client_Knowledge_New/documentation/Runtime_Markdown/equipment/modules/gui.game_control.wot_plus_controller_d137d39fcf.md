# gui.game_control.wot_plus_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.wot_plus_controller
- **Objects:** 350
- **Updated:** 2026-12-02 11:05:38

## Objects

### gui.game_control.wot_plus_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/wot_plus_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "AccountCommands", 
    "AsyncReturn", 
    "BigWorld", 
    "CallbackDelayer", 
    "CurtailingAwardsComposer", 
    "Enum", 
    "Event", 
    "IDLE_CREW_VEH_INV_ID", 
    "IDLE_CREW_XP_PDATA_KEY", 
    "IItemsCache", 
    "ISteamCompletionController", 
    "ISystemMessages", 
    "IUserSubscriptionsFetchController", 
    "IWotPlusController", 
    "LOG_ERROR_DEV", 
    "NotificationTypeTemplate", 
    "ONE_DAY", 
    "ONE_MINUTE", 
    "PIGGY_BANK_PDATA_KEY", 
    "PRO_BOOSTED_VEHICLE", 
    "PRO_BOOST_ACTIVATION_TIME", 
    "PRO_BOOST_PDATA_KEY", 
    "R", 
    "RENEWABLE_SUBSCRIPTION_ENTITLEMENTS", 
    "REQ_CRITERIA", 
    "RS_EXPIRATION_TIME", 
    "RS_SR_BACKGROUND", 
    "RS_SR_RIBBON", 
    "RS_TIER", 
    "SCH_CLIENT_MSG_TYPE", 
    "SUBSCRIPTION_CANCEL_STATUSES", 
    "SUBSCRIPTION_DURATION_LENGTH", 
    "ServiceRecordAssetManager", 
    "SimpleBonus", 
    "SubscriptionRequestPlatform", 
    "SubscriptionSettingsStorage", 
    "SubscriptionStatus", 
    "SystemMessages", 
    "UserSubscription", 
    "WotPlusAssistant", 
    "WotPlusController", 
    "WotPlusPeriodicityEnum", 
    "WotPlusState", 
    "WotPlusTier", 
    "_ProBoostMixin", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "condition", 
    "constants", 
    "dependency", 
    "findFirst", 
    "g_currentVehicle", 
    "g_playerEvents", 
    "logging", 
    "renewableSubscriptionsConfigSchema", 
    "settings", 
    "synchronizeDicts", 
    "time", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.AWARDS_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.game_control.wot_plus_controller.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.game_control.wot_plus_controller.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.game_control.wot_plus_controller.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.game_control.wot_plus_controller.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Events and Handlers

### gui.game_control.wot_plus_controller.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.game_control.wot_plus_controller.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.game_control.wot_plus_controller.CurtailingAwardsComposer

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

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.CurtailingAwardsComposer._getShortBonusesData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.CurtailingAwardsComposer"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.CurtailingAwardsComposer._isMergeAllow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.CurtailingAwardsComposer"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.CurtailingAwardsComposer._packBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.CurtailingAwardsComposer"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.CurtailingAwardsComposer._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preformattedBonuses, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.CurtailingAwardsComposer"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.CurtailingAwardsComposer._packMergedBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.CurtailingAwardsComposer"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.CurtailingAwardsComposer.getShortBonusesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.CurtailingAwardsComposer"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.Enum"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.Enum"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.game_control.wot_plus_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.Event"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.game_control.wot_plus_controller.IDLE_CREW_VEH_INV_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehInvID

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IDLE_CREW_XP_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

idleCrewXP

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IItemsCache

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

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.ISteamCompletionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isAddEmailOverlayShown", 
    "isConfirmEmailOverlayAllowed", 
    "isLockNotificationManagerNeeded", 
    "isSteamAccount", 
    "setAddEmailOverlayShown", 
    "setConfirmEmailOverlayAllowed"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.ISteamCompletionController.isAddEmailOverlayShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus_controller.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.ISteamCompletionController.isConfirmEmailOverlayAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus_controller.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.ISteamCompletionController.isLockNotificationManagerNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus_controller.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.game_control.wot_plus_controller.ISteamCompletionController.isSteamAccount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus_controller.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.ISteamCompletionController.setAddEmailOverlayShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.ISteamCompletionController.setConfirmEmailOverlayAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAllowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IUserSubscriptionsFetchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.platform.controller.IPlatformRequestController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController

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

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus_controller.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.game_control.wot_plus_controller.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus_controller.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus_controller.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus_controller.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.game_control.wot_plus_controller.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.game_control.wot_plus_controller.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### gui.game_control.wot_plus_controller.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus_controller.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Security and Validation

### gui.game_control.wot_plus_controller.LOG_ERROR_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.NotificationTypeTemplate

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ADDITIONAL_XP", 
    "BADGE", 
    "BATTLE_BONUSES", 
    "BATTLE_PASS", 
    "CREW_ASSISTANT", 
    "DAILY_ATTENDACES", 
    "EXCLUDED_MAPS", 
    "FREE_DEMOUNT", 
    "GOLD_RESERVES", 
    "OPTIONAL_DEVICES_ASSISTANT", 
    "PASSIVE_XP", 
    "PRO_BOOST", 
    "SERVICE_RECORD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getDisable", 
    "getEnable"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.game_control.wot_plus_controller.NotificationTypeTemplate._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.NotificationTypeTemplate"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.game_control.wot_plus_controller.NotificationTypeTemplate.getDisable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus_controller.NotificationTypeTemplate"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.game_control.wot_plus_controller.NotificationTypeTemplate.getEnable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus_controller.NotificationTypeTemplate"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.game_control.wot_plus_controller.ONE_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.ONE_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.PIGGY_BANK_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

piggyBank

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.PRO_BOOSTED_VEHICLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehInvID

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus_controller.PRO_BOOST_ACTIVATION_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

activationTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.PRO_BOOST_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wotPlusProBoost

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.R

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

**Additional Topics:** XML and Game Configuration, Entities and Components, User Interface, Resources and Configuration

### gui.game_control.wot_plus_controller.RENEWABLE_SUBSCRIPTION_ENTITLEMENTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL_TYPES", 
    "CORE", 
    "PRO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### gui.game_control.wot_plus_controller.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus_controller.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus_controller.RS_EXPIRATION_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

expiry

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.RS_SR_BACKGROUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

serviceRecordBackground

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.RS_SR_RIBBON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

serviceRecordRibbon

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.RS_TIER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tier

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SCH_CLIENT_MSG_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SUBSCRIPTION_DURATION_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2592000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.ServiceRecordAssetManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_onSyncFinished", 
    "clear", 
    "getBackground", 
    "getDownloadedBackgroundIDs", 
    "getDownloadedBackgrounds", 
    "getDownloadedRibbonIDs", 
    "getDownloadedRibbons", 
    "getRibbon", 
    "init", 
    "isSyncing", 
    "isUsingOfflineMode", 
    "sync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.ServiceRecordAssetManager._onSyncFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.ServiceRecordAssetManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.ServiceRecordAssetManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.ServiceRecordAssetManager"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.ServiceRecordAssetManager.getDownloadedBackgroundIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.ServiceRecordAssetManager"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.ServiceRecordAssetManager.getDownloadedBackgrounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.ServiceRecordAssetManager"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.ServiceRecordAssetManager.getRibbon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.ServiceRecordAssetManager"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.ServiceRecordAssetManager.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.ServiceRecordAssetManager"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.ServiceRecordAssetManager.isSyncing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.ServiceRecordAssetManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.ServiceRecordAssetManager.isUsingOfflineMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.ServiceRecordAssetManager"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.ServiceRecordAssetManager.sync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.ServiceRecordAssetManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_SimpleBonus__getCommonAwardsVOs", 
    "_format", 
    "_getWrappedBonusList", 
    "carouselFormat", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getCompensationReason", 
    "getContext", 
    "getDescription", 
    "getIcon", 
    "getIconBySize", 
    "getIconLabel", 
    "getIconResource", 
    "getLightViewModelData", 
    "getList", 
    "getName", 
    "getTooltip", 
    "getTooltipData", 
    "getTooltipIcon", 
    "getValue", 
    "getWrappedEpicBonusList", 
    "getWrappedLootBoxesBonusList", 
    "hasIconFormat", 
    "isCompensation", 
    "isEqual", 
    "isShowInGUI", 
    "itemsCache", 
    "setValue", 
    "updateContext", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus._SimpleBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus.carouselFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.game_control.wot_plus_controller.SimpleBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus.getCompensationReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus.getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.wot_plus_controller.SimpleBonus.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus.getIconBySize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus.getIconResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### gui.game_control.wot_plus_controller.SimpleBonus.getLightViewModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components

### gui.game_control.wot_plus_controller.SimpleBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus.getWrappedEpicBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus.getWrappedLootBoxesBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus.isCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus.isEqual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SimpleBonus.updateContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text

### gui.game_control.wot_plus_controller.SimpleBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SubscriptionRequestPlatform

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "STEAM", 
    "UNKNOWN", 
    "WG_PLATFORM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.game_control.wot_plus_controller.SubscriptionRequestPlatform._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionRequestPlatform"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 73, 
  "attribute_names": [
    "_getCurrentTierSettings", 
    "_getEnabledTierSettings", 
    "_getFeatureAvailability", 
    "_getSpecificTierSettings", 
    "_modelProvider", 
    "_tierID", 
    "getAdditionalXPBonusConfig", 
    "getAdditionalXPBonusCount", 
    "getAllProductCodes", 
    "getBadgesConfig", 
    "getBattleBonusesFeatureFactors", 
    "getBattlePassVehiclePointsListForMode", 
    "getBestBattlePassBonusTier", 
    "getCrewXPPerMinute", 
    "getDailyAttendanceQuestPrefix", 
    "getDefCrewXPPerMinute", 
    "getEnabledBadges", 
    "getExcludedMapsCount", 
    "getExclusiveVehicleConfig", 
    "getExclusiveVehicles", 
    "getExclusiveVehiclesCount", 
    "getGoldReserveGain", 
    "getMaxGoldReserveCapacity", 
    "getProBoostApplicableVehiclesLimit", 
    "getProBoostBonusFactors", 
    "getProBoostCompatibleVehicles", 
    "getProBoostCooldown", 
    "getProBoostExcludedTags", 
    "getProductCodesForTier", 
    "getTierAvailableFeatures", 
    "hasVehicleProBoostExcludedTags", 
    "isAdditionalXPBonusAvailable", 
    "isAdditionalXPBonusEnabled", 
    "isBadgesAvailable", 
    "isBadgesEnabled", 
    "isBattleBonusesAvailable", 
    "isBattleBonusesEnabled", 
    "isBattlePassBonusIncludedInAnyTier", 
    "isBattlePassFeatureAvailable", 
    "isBattlePassFeatureEnabled", 
    "isCrewAssistantAvailable", 
    "isCrewAssistantEnabled", 
    "isDailyAttendanceFeatureAvailable", 
    "isDailyAttendanceFeatureEnabled", 
    "isEnabledForSteam", 
    "isExcludedMapFeatureAvailable", 
    "isExcludedMapFeatureEnabled", 
    "isExclusiveVehicleAvailable", 
    "isExclusiveVehicleEnabled", 
    "isFreeDeluxeEquipmentDemountingAvailable", 
    "isFreeDeluxeEquipmentDemountingEnabled", 
    "isFreeEquipmentDemountingAvailable", 
    "isFreeEquipmentDemountingEnabled", 
    "isGoldReserveFeatureAvailable", 
    "isGoldReserveFeatureEnabled", 
    "isOptionalDevicesAssistantAvailable", 
    "isOptionalDevicesAssistantEnabled", 
    "isPassiveCrewXPAvailable", 
    "isPassiveCrewXPEnabled", 
    "isProBoostFeatureAvailable", 
    "isProBoostFeatureEnabled", 
    "isProductEnabledForSteam", 
    "isRenewableSubscriptionEnabled", 
    "isServiceRecordCustomizationAvailable", 
    "isServiceRecordCustomizationEnabled", 
    "isVehicleProBoostCompatible", 
    "iterTier", 
    "reverseIterTiers", 
    "updateTierID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage._getCurrentTierSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage._getEnabledTierSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage._getFeatureAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage._getSpecificTierSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getAdditionalXPBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getAdditionalXPBonusCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getAllProductCodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Store and Purchases

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getBadgesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getBattleBonusesFeatureFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getBattlePassVehiclePointsListForMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getBestBattlePassBonusTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getCrewXPPerMinute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Resources and Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getDailyAttendanceQuestPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getDefCrewXPPerMinute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Resources and Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getEnabledBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getExcludedMapsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getExclusiveVehicleConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Vehicles

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getExclusiveVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Vehicles

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getGoldReserveGain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleType, battleModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getMaxGoldReserveCapacity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProBoostApplicableVehiclesLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Vehicles

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProBoostBonusFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProBoostCompatibleVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Vehicles

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProBoostCooldown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProBoostExcludedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProductCodesForTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Store and Purchases

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getTierAvailableFeatures

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.hasVehicleProBoostExcludedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Vehicles

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isAdditionalXPBonusAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isAdditionalXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBadgesAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBadgesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBattleBonusesAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBattleBonusesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBattlePassBonusIncludedInAnyTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBattlePassFeatureAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBattlePassFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isCrewAssistantAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Resources and Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isCrewAssistantEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Resources and Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isDailyAttendanceFeatureAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isDailyAttendanceFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isEnabledForSteam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isExcludedMapFeatureAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isExcludedMapFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isExclusiveVehicleAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Vehicles

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isExclusiveVehicleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Vehicles

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isFreeEquipmentDemountingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isFreeEquipmentDemountingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isGoldReserveFeatureAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isGoldReserveFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isOptionalDevicesAssistantAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isOptionalDevicesAssistantEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isPassiveCrewXPAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Resources and Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isPassiveCrewXPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Resources and Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isProBoostFeatureAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isProBoostFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isProductEnabledForSteam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Store and Purchases

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isRenewableSubscriptionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isServiceRecordCustomizationAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isServiceRecordCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isVehicleProBoostCompatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Vehicles

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.iterTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.reverseIterTiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.updateTierID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.SubscriptionStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ACTIVE", 
    "GDPR_SUSPENDED", 
    "INACTIVE", 
    "NEW", 
    "NEXT_PAYMENT_UNAVAILABLE", 
    "WAITING_FOR_PURCHASE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.SubscriptionStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionStatus"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.UserSubscription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "billingPeriod", 
    "loadFromData", 
    "nextBillingTime", 
    "platform", 
    "productCode", 
    "status", 
    "subscriptionId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.UserSubscription.loadFromData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscriptionData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.UserSubscription"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusAssistant

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_LOADOUT_TYPES_TO_REQUEST", 
    "_fetchLoadouts", 
    "addLoadoutType", 
    "clear", 
    "clearWithCacheDelete", 
    "crewAssistant", 
    "destroy", 
    "heatCache", 
    "optDeviceAssistant", 
    "start", 
    "subscriptionValidated"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusAssistant._fetchLoadouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusAssistant"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusAssistant.addLoadoutType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, loadoutType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusAssistant"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusAssistant.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusAssistant"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusAssistant.clearWithCacheDelete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusAssistant"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusAssistant.crewAssistant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusAssistant"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusAssistant.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusAssistant"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusAssistant.heatCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusAssistant"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusAssistant.optDeviceAssistant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusAssistant"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusAssistant.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusAssistant"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusAssistant.subscriptionValidated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusAssistant"
}

**Additional Topics:** Entities and Components, User Interface, Security and Validation

### gui.game_control.wot_plus_controller.WotPlusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 72, 
  "attribute_names": [
    "_SUBSCRIPTION_INVALIDATE_TIMEOUT", 
    "_cancelScheduledInvalidation", 
    "_invalidateCallback", 
    "_invalidateProBoost", 
    "_invalidateSubscriptionState", 
    "_itemsCache", 
    "_notifyClient", 
    "_onClientUpdate", 
    "_onCmdResponseReceived", 
    "_onConfigModelUpdated", 
    "_onRenewableSubscriptionStatusChanged", 
    "_refreshAssistance", 
    "_resolveSubscriptionAndSteamState", 
    "_scheduleInvalidation", 
    "_steamCompletionCtrl", 
    "_systemMessages", 
    "_userSubscriptionsFetchController", 
    "activateProBoostOnCurrentVehicleDev", 
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "fini", 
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
    "giveAttendanceRewardDev", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "ifAccount", 
    "init", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onDailyAttendanceUpdate", 
    "onDisconnected", 
    "onLobbyStarted", 
    "processSwitchNotifications", 
    "refreshProBoostCooldownDev", 
    "selectIdleCrewXPVehicle", 
    "setWotPlusStateDev", 
    "shouldRedirectToSteam", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IWotPlusController", 
    "gui.game_control.wot_plus_controller._ProBoostMixin", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController._cancelScheduledInvalidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Timers and Scheduling, Entities and Components, User Interface, Security and Validation

### gui.game_control.wot_plus_controller.WotPlusController._invalidateCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.game_control.wot_plus_controller.WotPlusController._invalidateProBoost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Security and Validation

### gui.game_control.wot_plus_controller.WotPlusController._invalidateSubscriptionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Security and Validation

### gui.game_control.wot_plus_controller.WotPlusController._notifyClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lastSeenStatus, currentStatus, notifications)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.game_control.wot_plus_controller.WotPlusController._onClientUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController._onCmdResponseReceived

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Resources and Configuration

### gui.game_control.wot_plus_controller.WotPlusController._onRenewableSubscriptionStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController._refreshAssistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController._resolveSubscriptionAndSteamState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController._scheduleInvalidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Security and Validation, Timers and Scheduling

### gui.game_control.wot_plus_controller.WotPlusController.activateProBoostOnCurrentVehicleDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus_controller.WotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus_controller.WotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.game_control.wot_plus_controller.WotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus_controller.WotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus_controller.WotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus_controller.WotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.giveAttendanceRewardDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.game_control.wot_plus_controller.WotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus_controller.WotPlusController.ifAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.game_control.wot_plus_controller.WotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.game_control.wot_plus_controller.WotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### gui.game_control.wot_plus_controller.WotPlusController.refreshProBoostCooldownDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus_controller.WotPlusController.setWotPlusStateDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.shouldRedirectToSteam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Security and Validation

### gui.game_control.wot_plus_controller.WotPlusPeriodicityEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "P12MONTHS", 
    "P6MONTHS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### gui.game_control.wot_plus_controller.WotPlusPeriodicityEnum._member_type_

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
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusPeriodicityEnum"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text, Timers and Scheduling

### gui.game_control.wot_plus_controller.WotPlusState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
    "CANCELLED", 
    "INACTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusState"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.WotPlusTier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CORE", 
    "NONE", 
    "PRO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller._ProBoostMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_callOnCooldownIsFinishedEvent", 
    "ifAccount", 
    "isProBoostTimerRunning", 
    "startProBoostTimer", 
    "stopProBoostTimer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller._ProBoostMixin._callOnCooldownIsFinishedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller._ProBoostMixin"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.game_control.wot_plus_controller._ProBoostMixin.ifAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller._ProBoostMixin"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller._ProBoostMixin.isProBoostTimerRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller._ProBoostMixin"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### gui.game_control.wot_plus_controller._ProBoostMixin.startProBoostTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, remainingTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller._ProBoostMixin"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### gui.game_control.wot_plus_controller._ProBoostMixin.stopProBoostTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus_controller._ProBoostMixin"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### gui.game_control.wot_plus_controller._logger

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

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics

### gui.game_control.wot_plus_controller.condition

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus_controller.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus_controller.g_playerEvents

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

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.game_control.wot_plus_controller.renewableSubscriptionsConfigSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### gui.game_control.wot_plus_controller.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.time

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

time() -> floating point number

Return the current time in seconds since the Epoch.
Fractions of a second may be present if the system clock provides them.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.game_control.wot_plus_controller.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.game_control.wot_plus_controller.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

## Relationships

- gui.game_control.wot_plus_controller.NotificationTypeTemplate - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.wot_plus_controller.NotificationTypeTemplate - **DECLARES_PROPERTY** -> gui.game_control.wot_plus_controller.NotificationTypeTemplate.getEnable (Runtime property descriptor)
- gui.game_control.wot_plus_controller.NotificationTypeTemplate - **DECLARES_PROPERTY** -> gui.game_control.wot_plus_controller.NotificationTypeTemplate.getDisable (Runtime property descriptor)
- gui.game_control.wot_plus_controller.NotificationTypeTemplate - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.NotificationTypeTemplate._member_type_ (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.formattedList (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.getList (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.updateContext (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.getTooltipData (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.getDescription (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.hasIconFormat (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.getLightViewModelData (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.getIconLabel (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.getWrappedEpicBonusList (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus._SimpleBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus._format (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.getName (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.isShowInGUI (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus._getWrappedBonusList (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.setValue (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.format (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.wrapToItemsPack (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.getCompensationReason (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.getContext (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.getIconResource (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.getTooltip (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.isCompensation (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.formatValue (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.getValue (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.getIcon (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.carouselFormat (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.isEqual (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.getTooltipIcon (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SimpleBonus.getIconBySize (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IUserSubscriptionsFetchController - **INHERITS** -> skeletons.gui.platform.controller.IPlatformRequestController (Runtime class __bases__)
- gui.game_control.wot_plus_controller - **EXPOSES_RUNTIME_INSTANCE** -> renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- gui.game_control.wot_plus_controller.SubscriptionStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.wot_plus_controller.SubscriptionStatus - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionStatus._member_type_ (Runtime class dictionary)
- gui.game_control.wot_plus_controller.UserSubscription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller.UserSubscription - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.UserSubscription.loadFromData (Runtime class dictionary)
- gui.game_control.wot_plus_controller - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.game_control.wot_plus_controller.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.game_control.wot_plus_controller.CurtailingAwardsComposer - **INHERITS** -> gui.server_events.awards_formatters.QuestsBonusComposer (Runtime class __bases__)
- gui.game_control.wot_plus_controller.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.CurtailingAwardsComposer.getShortBonusesData (Runtime class dictionary)
- gui.game_control.wot_plus_controller.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.CurtailingAwardsComposer._packMergedBonuses (Runtime class dictionary)
- gui.game_control.wot_plus_controller.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.CurtailingAwardsComposer._packBonuses (Runtime class dictionary)
- gui.game_control.wot_plus_controller.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.CurtailingAwardsComposer._isMergeAllow (Runtime class dictionary)
- gui.game_control.wot_plus_controller.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.CurtailingAwardsComposer._getShortBonusesData (Runtime class dictionary)
- gui.game_control.wot_plus_controller.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.CurtailingAwardsComposer._packBonus (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isRenewableSubscriptionEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage._getCurrentTierSettings (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getDefCrewXPPerMinute (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isProBoostFeatureAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isFreeEquipmentDemountingEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isCrewAssistantAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getBadgesConfig (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isCrewAssistantEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getAdditionalXPBonusConfig (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProBoostBonusFactors (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isGoldReserveFeatureAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage._getFeatureAvailability (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBadgesEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isPassiveCrewXPEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage._getSpecificTierSettings (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.reverseIterTiers (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBattleBonusesEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isExclusiveVehicleEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBattlePassBonusIncludedInAnyTier (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBattleBonusesAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getMaxGoldReserveCapacity (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getExclusiveVehicles (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProBoostExcludedTags (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBattlePassFeatureEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isServiceRecordCustomizationEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getGoldReserveGain (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isProBoostFeatureEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getExclusiveVehiclesCount (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getAllProductCodes (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getEnabledBadges (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isServiceRecordCustomizationAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isDailyAttendanceFeatureAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isExclusiveVehicleAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProductCodesForTier (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.hasVehicleProBoostExcludedTags (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getCrewXPPerMinute (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isFreeEquipmentDemountingAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProBoostCooldown (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isAdditionalXPBonusEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getDailyAttendanceQuestPrefix (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBadgesAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProBoostApplicableVehiclesLimit (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.iterTier (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getBattlePassVehiclePointsListForMode (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getBestBattlePassBonusTier (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProBoostCompatibleVehicles (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isVehicleProBoostCompatible (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isDailyAttendanceFeatureEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.updateTierID (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isExcludedMapFeatureAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage._getEnabledTierSettings (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isAdditionalXPBonusAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getBattleBonusesFeatureFactors (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getExclusiveVehicleConfig (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getAdditionalXPBonusCount (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isPassiveCrewXPAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isProductEnabledForSteam (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isEnabledForSteam (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getTierAvailableFeatures (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isOptionalDevicesAssistantEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isGoldReserveFeatureEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getExcludedMapsCount (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isExcludedMapFeatureEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isOptionalDevicesAssistantAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBattlePassFeatureAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller._ProBoostMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller._ProBoostMixin - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller._ProBoostMixin.isProBoostTimerRunning (Runtime class dictionary)
- gui.game_control.wot_plus_controller._ProBoostMixin - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller._ProBoostMixin._callOnCooldownIsFinishedEvent (Runtime class dictionary)
- gui.game_control.wot_plus_controller._ProBoostMixin - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller._ProBoostMixin.startProBoostTimer (Runtime class dictionary)
- gui.game_control.wot_plus_controller._ProBoostMixin - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller._ProBoostMixin.stopProBoostTimer (Runtime class dictionary)
- gui.game_control.wot_plus_controller._ProBoostMixin - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller._ProBoostMixin.ifAccount (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusTier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller.Enum - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.Enum._member_type_ (Runtime class dictionary)
- gui.game_control.wot_plus_controller.Enum - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.Enum._convert (Runtime class dictionary)
- gui.game_control.wot_plus_controller.RENEWABLE_SUBSCRIPTION_ENTITLEMENTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.wot_plus_controller - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.game_control.wot_plus_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.wot_plus_controller.WotPlusController - **INHERITS** -> skeletons.gui.game_control.IWotPlusController (Runtime class __bases__)
- gui.game_control.wot_plus_controller.WotPlusController - **INHERITS** -> gui.game_control.wot_plus_controller._ProBoostMixin (Runtime class __bases__)
- gui.game_control.wot_plus_controller.WotPlusController - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController._cancelScheduledInvalidation (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.fini (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController._invalidateProBoost (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.getStartTime (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.getTier (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.setWotPlusStateDev (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.getState (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController._scheduleInvalidation (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.onDisconnected (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.activateProBoostOnCurrentVehicleDev (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.shouldRedirectToSteam (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController._refreshAssistance (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.init (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.getExpiryTime (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController._invalidateSubscriptionState (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController._onClientUpdate (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController._notifyClient (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.refreshProBoostCooldownDev (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.getGoldReserve (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController._resolveSubscriptionAndSteamState (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController._onCmdResponseReceived (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController._invalidateCallback (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController._onRenewableSubscriptionStatusChanged (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.hasSubscription (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.ifAccount (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController._onConfigModelUpdated (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusController.giveAttendanceRewardDev (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.wot_plus_controller.WotPlusState - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusState._member_type_ (Runtime class dictionary)
- gui.game_control.wot_plus_controller.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.wot_plus_controller.ISteamCompletionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.wot_plus_controller.ISteamCompletionController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.ISteamCompletionController.setAddEmailOverlayShown (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ISteamCompletionController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.ISteamCompletionController.setConfirmEmailOverlayAllowed (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.game_control.wot_plus_controller.ISteamCompletionController.isLockNotificationManagerNeeded (Runtime property descriptor)
- gui.game_control.wot_plus_controller.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.game_control.wot_plus_controller.ISteamCompletionController.isAddEmailOverlayShown (Runtime property descriptor)
- gui.game_control.wot_plus_controller.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.game_control.wot_plus_controller.ISteamCompletionController.isSteamAccount (Runtime property descriptor)
- gui.game_control.wot_plus_controller.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.game_control.wot_plus_controller.ISteamCompletionController.isConfirmEmailOverlayAllowed (Runtime property descriptor)
- gui.game_control.wot_plus_controller - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.wot_plus_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.wot_plus_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.wot_plus_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.wot_plus_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.wot_plus_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.wot_plus_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.wot_plus_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.wot_plus_controller - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.game_control.wot_plus_controller.SCH_CLIENT_MSG_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.wot_plus_controller.WotPlusPeriodicityEnum - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.game_control.wot_plus_controller.WotPlusPeriodicityEnum - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusPeriodicityEnum._member_type_ (Runtime class dictionary)
- gui.game_control.wot_plus_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.wot_plus_controller - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.game_control.wot_plus_controller.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.game_control.wot_plus_controller.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.game_control.wot_plus_controller.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.game_control.wot_plus_controller.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.game_control.wot_plus_controller.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.game_control.wot_plus_controller.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.CallbackDelayer.destroy (Runtime class dictionary)
- gui.game_control.wot_plus_controller.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionRequestPlatform - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.wot_plus_controller.SubscriptionRequestPlatform - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.SubscriptionRequestPlatform._member_type_ (Runtime class dictionary)
- gui.game_control.wot_plus_controller - **IMPORTS** -> gui.server_events.settings (Runtime module namespace reference)
- gui.game_control.wot_plus_controller.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.getState (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.getTier (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.game_control.wot_plus_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.game_control.wot_plus_controller.Event - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.Event.clear (Runtime class dictionary)
- gui.game_control.wot_plus_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.wot_plus_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_control.wot_plus_controller.WotPlusAssistant - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller.WotPlusAssistant - **DECLARES_PROPERTY** -> gui.game_control.wot_plus_controller.WotPlusAssistant.optDeviceAssistant (Runtime property descriptor)
- gui.game_control.wot_plus_controller.WotPlusAssistant - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusAssistant.clearWithCacheDelete (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusAssistant - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusAssistant.addLoadoutType (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusAssistant - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusAssistant.clear (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusAssistant - **DECLARES_PROPERTY** -> gui.game_control.wot_plus_controller.WotPlusAssistant.crewAssistant (Runtime property descriptor)
- gui.game_control.wot_plus_controller.WotPlusAssistant - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusAssistant._fetchLoadouts (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusAssistant - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusAssistant.start (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusAssistant - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusAssistant.subscriptionValidated (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusAssistant - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusAssistant.heatCache (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusAssistant - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.WotPlusAssistant.destroy (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.ServiceRecordAssetManager.getRibbon (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.ServiceRecordAssetManager.getDownloadedBackgrounds (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.ServiceRecordAssetManager.clear (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.ServiceRecordAssetManager.sync (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.ServiceRecordAssetManager.isUsingOfflineMode (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.ServiceRecordAssetManager._onSyncFinished (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.ServiceRecordAssetManager.getDownloadedBackgroundIDs (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.ServiceRecordAssetManager.init (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.ServiceRecordAssetManager.isSyncing (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.ServiceRecordAssetManager.getDownloadedRibbonIDs (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.ServiceRecordAssetManager.getDownloadedRibbons (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.ServiceRecordAssetManager.getBackground (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.ISystemMessages.init (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ISystemMessages - **DECLARES_PROPERTY** -> gui.game_control.wot_plus_controller.ISystemMessages.proto (Runtime property descriptor)
- gui.game_control.wot_plus_controller.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.ISystemMessages.destroy (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.wot_plus_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)