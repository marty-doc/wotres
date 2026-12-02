# uilogging.wot_plus.loggers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Logging and Diagnostics
- **Identifier:** REPL://module/uilogging.wot_plus.loggers
- **Objects:** 113
- **Updated:** 2026-12-02 11:23:16

## Objects

### uilogging.wot_plus.loggers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/wot_plus/loggers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "AccountDashboardFeature", 
    "BONUS_NAME_TO_ITEM_MAP", 
    "Enum", 
    "FEATURE", 
    "IItemsCache", 
    "IWotPlusController", 
    "MIN_VIEW_TIME", 
    "MetricsLogger", 
    "PREMIUM_TYPE", 
    "PremiumAccountStateStr", 
    "RewardScreenTooltips", 
    "SubscriptionStateMixinKeys", 
    "SubscriptionsStateMixin", 
    "TYPE_CHECKING", 
    "WOT_PLUS_STATE_TO_LOG_STATE_MAP", 
    "WoTPlusBonusType", 
    "WotPlusAccountDashboardLogger", 
    "WotPlusAccountDashboardWidgetLogger", 
    "WotPlusEventLogger", 
    "WotPlusHeaderLogger", 
    "WotPlusHeaderTooltipLogger", 
    "WotPlusInfoPageLogger", 
    "WotPlusKeys", 
    "WotPlusLogActions", 
    "WotPlusReservesLogger", 
    "WotPlusRewardScreenLogger", 
    "WotPlusRewardTooltipLogger", 
    "WotPlusState", 
    "WotPlusStateStr", 
    "WotPlusSubscriptionViewLogger", 
    "WotPlusViewCloseLogger", 
    "WotPlusViewLogger", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "noexcept"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.AccountDashboardFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "EXCLUDED_MAPS_WIDGET", 
    "RESERVE_WIDGET", 
    "SUBSCRIPTION_WIDGET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.AccountDashboardFeature._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.AccountDashboardFeature"
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.Enum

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

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.Enum"
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.Enum"
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.FEATURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wot_plus

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.IItemsCache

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

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.wot_plus.loggers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.wot_plus.loggers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.wot_plus.loggers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.wot_plus.loggers.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### uilogging.wot_plus.loggers.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### uilogging.wot_plus.loggers.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### uilogging.wot_plus.loggers.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### uilogging.wot_plus.loggers.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### uilogging.wot_plus.loggers.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### uilogging.wot_plus.loggers.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### uilogging.wot_plus.loggers.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### uilogging.wot_plus.loggers.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### uilogging.wot_plus.loggers.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### uilogging.wot_plus.loggers.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### uilogging.wot_plus.loggers.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### uilogging.wot_plus.loggers.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### uilogging.wot_plus.loggers.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### uilogging.wot_plus.loggers.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Security and Validation

### uilogging.wot_plus.loggers.MIN_VIEW_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.wot_plus.loggers.MetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.wot_plus.loggers.MetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.MetricsLogger"
}

### uilogging.wot_plus.loggers.MetricsLogger.logOnce

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.wot_plus.loggers.MetricsLogger.stopAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.wot_plus.loggers.PREMIUM_TYPE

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

**Additional Topics:** Equipment and Consumables, Store and Purchases

### uilogging.wot_plus.loggers.PREMIUM_TYPE.activePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, premMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.PREMIUM_TYPE"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### uilogging.wot_plus.loggers.PREMIUM_TYPE.initialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.PREMIUM_TYPE"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### uilogging.wot_plus.loggers.PremiumAccountStateStr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ACTIVE", 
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

**Additional Topics:** Equipment and Consumables, Store and Purchases

### uilogging.wot_plus.loggers.PremiumAccountStateStr._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.PremiumAccountStateStr"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### uilogging.wot_plus.loggers.RewardScreenTooltips

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ATTENDANCE_REWARD", 
    "EXCLUDED_MAP", 
    "EXCLUSIVE_VEHICLE", 
    "FREE_EQUIPMENT_MOVEMENT", 
    "GOLD_RESERVE", 
    "PASSIVE_CREW_XP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### uilogging.wot_plus.loggers.RewardScreenTooltips._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.RewardScreenTooltips"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### uilogging.wot_plus.loggers.SubscriptionStateMixinKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "PREMIUM", 
    "WOT_PLUS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.SubscriptionStateMixinKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.SubscriptionStateMixinKeys"
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.SubscriptionsStateMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_formatState", 
    "_getPremiumAccountStateSerialized", 
    "_getWotPlusStateSerialized", 
    "_itemsCache", 
    "_wotPlusCtrl", 
    "getSubscriptionsStatesSerialized"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.SubscriptionsStateMixin._formatState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.SubscriptionsStateMixin"
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.SubscriptionsStateMixin._getPremiumAccountStateSerialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.SubscriptionsStateMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### uilogging.wot_plus.loggers.SubscriptionsStateMixin._getWotPlusStateSerialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.SubscriptionsStateMixin"
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.SubscriptionsStateMixin.getSubscriptionsStatesSerialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.SubscriptionsStateMixin"
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.WoTPlusBonusType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ADDITIONAL_BONUSES", 
    "ATTENDANCE_REWARD", 
    "BADGES", 
    "BATTLE_BONUSES", 
    "BATTLE_PASS_PLUS", 
    "EXCLUDED_MAP", 
    "EXCLUSIVE_VEHICLE", 
    "FREE_EQUIPMENT_DEMOUNTING", 
    "GOLD_BANK", 
    "IDLE_CREW_XP", 
    "OPTIONAL_DEVICES_ASSISTANT", 
    "PRO_BOOST", 
    "SERVICE_RECORD_CUSTOMIZATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.WotPlusAccountDashboardLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onViewFinalize"
  ], 
  "bases": [
    "uilogging.wot_plus.loggers.WotPlusViewCloseLogger", 
    "uilogging.wot_plus.loggers.SubscriptionsStateMixin"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.WotPlusAccountDashboardLogger.onViewFinalize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusAccountDashboardLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.wot_plus.loggers.WotPlusAccountDashboardWidgetLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "logWidgetClickEvent"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger", 
    "uilogging.wot_plus.loggers.SubscriptionsStateMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.wot_plus.loggers.WotPlusAccountDashboardWidgetLogger.logWidgetClickEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusAccountDashboardWidgetLogger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### uilogging.wot_plus.loggers.WotPlusEventLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_eventParent", 
    "logClickEvent", 
    "logCloseEvent"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### uilogging.wot_plus.loggers.WotPlusEventLogger.logClickEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusEventLogger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### uilogging.wot_plus.loggers.WotPlusEventLogger.logCloseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusEventLogger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### uilogging.wot_plus.loggers.WotPlusHeaderLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "logClickEvent"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.WotPlusHeaderLogger.logClickEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusHeaderLogger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### uilogging.wot_plus.loggers.WotPlusHeaderTooltipLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onViewFinalize"
  ], 
  "bases": [
    "uilogging.wot_plus.loggers.WotPlusViewLogger"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.WotPlusHeaderTooltipLogger.onViewFinalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusHeaderTooltipLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.wot_plus.loggers.WotPlusInfoPageLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "logInfoPage"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger", 
    "uilogging.wot_plus.loggers.SubscriptionsStateMixin"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.WotPlusInfoPageLogger.logInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusInfoPageLogger"
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.WotPlusKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ACCOUNT_DASHBOARD", 
    "CLOSE_BUTTON", 
    "DETAILS_BUTTON", 
    "HANGAR", 
    "HEADER_TOOLTIP", 
    "INFO_BUTTON", 
    "RESERVE_AWARD_VIEW", 
    "RESERVE_VIEW", 
    "REWARD_SCREEN", 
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

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.WotPlusKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusKeys"
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.WotPlusLogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CLICK", 
    "CLOSE", 
    "VIEWED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.WotPlusLogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusLogActions"
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.WotPlusReservesLogger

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

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.WotPlusReservesLogger.logClickEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusReservesLogger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### uilogging.wot_plus.loggers.WotPlusReservesLogger.onViewFinalize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusReservesLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.wot_plus.loggers.WotPlusRewardScreenLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "uilogging.wot_plus.loggers.WotPlusViewCloseLogger"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### uilogging.wot_plus.loggers.WotPlusRewardTooltipLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "uilogging.wot_plus.loggers.WotPlusViewLogger"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### uilogging.wot_plus.loggers.WotPlusState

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

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.WotPlusState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusState"
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.WotPlusStateStr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE", 
    "SUSPENDED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.WotPlusStateStr._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusStateStr"
}

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.WotPlusSubscriptionViewLogger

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

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.wot_plus.loggers.WotPlusSubscriptionViewLogger.logClickEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusSubscriptionViewLogger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### uilogging.wot_plus.loggers.WotPlusSubscriptionViewLogger.onViewFinalize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusSubscriptionViewLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.wot_plus.loggers.WotPlusViewCloseLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "logCloseEvent"
  ], 
  "bases": [
    "uilogging.wot_plus.loggers.WotPlusViewLogger"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.wot_plus.loggers.WotPlusViewCloseLogger.logCloseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusViewCloseLogger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### uilogging.wot_plus.loggers.WotPlusViewLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_item", 
    "_viewParent", 
    "onViewFinalize", 
    "onViewInitialize"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.wot_plus.loggers.WotPlusViewLogger.onViewFinalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusViewLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.wot_plus.loggers.WotPlusViewLogger.onViewInitialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusViewLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.wot_plus.loggers._logger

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

**Additional Topics:** Equipment and Consumables

### uilogging.wot_plus.loggers.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- uilogging.wot_plus.loggers.WotPlusState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusState - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.WotPlusState._member_type_ (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusHeaderLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusHeaderLogger - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.WotPlusHeaderLogger.logClickEvent (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusStateStr - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusStateStr - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.WotPlusStateStr._member_type_ (Runtime class dictionary)
- uilogging.wot_plus.loggers.SubscriptionsStateMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.wot_plus.loggers.SubscriptionsStateMixin - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.SubscriptionsStateMixin._getWotPlusStateSerialized (Runtime class dictionary)
- uilogging.wot_plus.loggers.SubscriptionsStateMixin - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.SubscriptionsStateMixin.getSubscriptionsStatesSerialized (Runtime class dictionary)
- uilogging.wot_plus.loggers.SubscriptionsStateMixin - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.SubscriptionsStateMixin._formatState (Runtime class dictionary)
- uilogging.wot_plus.loggers.SubscriptionsStateMixin - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.SubscriptionsStateMixin._getPremiumAccountStateSerialized (Runtime class dictionary)
- uilogging.wot_plus.loggers.SubscriptionStateMixinKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.loggers.SubscriptionStateMixinKeys - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.SubscriptionStateMixinKeys._member_type_ (Runtime class dictionary)
- uilogging.wot_plus.loggers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- uilogging.wot_plus.loggers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- uilogging.wot_plus.loggers.IItemsCache - **DECLARES_PROPERTY** -> uilogging.wot_plus.loggers.IItemsCache.waitForSync (Runtime property descriptor)
- uilogging.wot_plus.loggers.IItemsCache - **DECLARES_PROPERTY** -> uilogging.wot_plus.loggers.IItemsCache.items (Runtime property descriptor)
- uilogging.wot_plus.loggers.IItemsCache - **DECLARES_PROPERTY** -> uilogging.wot_plus.loggers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- uilogging.wot_plus.loggers.IItemsCache - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IItemsCache.update (Runtime class dictionary)
- uilogging.wot_plus.loggers.IItemsCache - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IItemsCache.fini (Runtime class dictionary)
- uilogging.wot_plus.loggers.IItemsCache - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IItemsCache.init (Runtime class dictionary)
- uilogging.wot_plus.loggers.IItemsCache - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IItemsCache.onDisconnected (Runtime class dictionary)
- uilogging.wot_plus.loggers.PremiumAccountStateStr - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.loggers.PremiumAccountStateStr - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.PremiumAccountStateStr._member_type_ (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusInfoPageLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusInfoPageLogger - **INHERITS** -> uilogging.wot_plus.loggers.SubscriptionsStateMixin (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusInfoPageLogger - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.WotPlusInfoPageLogger.logInfoPage (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusReservesLogger - **INHERITS** -> uilogging.wot_plus.loggers.WotPlusViewCloseLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusReservesLogger - **INHERITS** -> uilogging.wot_plus.loggers.SubscriptionsStateMixin (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusReservesLogger - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.WotPlusReservesLogger.onViewFinalize (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusReservesLogger - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.WotPlusReservesLogger.logClickEvent (Runtime class dictionary)
- uilogging.wot_plus.loggers.RewardScreenTooltips - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.loggers.RewardScreenTooltips - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.RewardScreenTooltips._member_type_ (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusViewCloseLogger - **INHERITS** -> uilogging.wot_plus.loggers.WotPlusViewLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusViewCloseLogger - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.WotPlusViewCloseLogger.logCloseEvent (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusKeys - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.WotPlusKeys._member_type_ (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusRewardScreenLogger - **INHERITS** -> uilogging.wot_plus.loggers.WotPlusViewCloseLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers - **IMPORTS** -> logging (Runtime module namespace reference)
- uilogging.wot_plus.loggers.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.getStartTime (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.getGoldReserve (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.getState (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.hasSubscription (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.getExpiryTime (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.getTier (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusViewLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusViewLogger - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.WotPlusViewLogger.onViewFinalize (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusViewLogger - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.WotPlusViewLogger.onViewInitialize (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusAccountDashboardWidgetLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusAccountDashboardWidgetLogger - **INHERITS** -> uilogging.wot_plus.loggers.SubscriptionsStateMixin (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusAccountDashboardWidgetLogger - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.WotPlusAccountDashboardWidgetLogger.logWidgetClickEvent (Runtime class dictionary)
- uilogging.wot_plus.loggers.PREMIUM_TYPE - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- uilogging.wot_plus.loggers.PREMIUM_TYPE - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.PREMIUM_TYPE.initialData (Runtime class dictionary)
- uilogging.wot_plus.loggers.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.wot_plus.loggers.Enum - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.Enum._member_type_ (Runtime class dictionary)
- uilogging.wot_plus.loggers.Enum - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.Enum._convert (Runtime class dictionary)
- uilogging.wot_plus.loggers.AccountDashboardFeature - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.loggers.AccountDashboardFeature - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.AccountDashboardFeature._member_type_ (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusLogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusLogActions - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.WotPlusLogActions._member_type_ (Runtime class dictionary)
- uilogging.wot_plus.loggers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- uilogging.wot_plus.loggers.WotPlusEventLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusEventLogger - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.WotPlusEventLogger.logCloseEvent (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusEventLogger - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.WotPlusEventLogger.logClickEvent (Runtime class dictionary)
- uilogging.wot_plus.loggers.MetricsLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.MetricsLogger.log (Runtime class dictionary)
- uilogging.wot_plus.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.wot_plus.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusHeaderTooltipLogger - **INHERITS** -> uilogging.wot_plus.loggers.WotPlusViewLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusHeaderTooltipLogger - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.WotPlusHeaderTooltipLogger.onViewFinalize (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusAccountDashboardLogger - **INHERITS** -> uilogging.wot_plus.loggers.WotPlusViewCloseLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusAccountDashboardLogger - **INHERITS** -> uilogging.wot_plus.loggers.SubscriptionsStateMixin (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusAccountDashboardLogger - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.WotPlusAccountDashboardLogger.onViewFinalize (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusSubscriptionViewLogger - **INHERITS** -> uilogging.wot_plus.loggers.WotPlusViewCloseLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusSubscriptionViewLogger - **INHERITS** -> uilogging.wot_plus.loggers.SubscriptionsStateMixin (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusSubscriptionViewLogger - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.WotPlusSubscriptionViewLogger.onViewFinalize (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusSubscriptionViewLogger - **DECLARES_METHOD** -> uilogging.wot_plus.loggers.WotPlusSubscriptionViewLogger.logClickEvent (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusRewardTooltipLogger - **INHERITS** -> uilogging.wot_plus.loggers.WotPlusViewLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.WoTPlusBonusType - **INHERITS** -> __builtin__.object (Runtime class __bases__)