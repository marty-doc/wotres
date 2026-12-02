# web.web_client_api.shop.renewable_subscription

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.shop.renewable_subscription
- **Objects:** 54
- **Updated:** 2026-12-02 11:23:45

## Objects

### web.web_client_api.shop.renewable_subscription

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/shop/renewable_subscription.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "IWotPlusController", 
    "RenewableSubWebApiMixin", 
    "W2CSchema", 
    "WotPlusInfoPageLogger", 
    "WotPlusInfoPageSource", 
    "WotPlusTier", 
    "_TIER_TO_STRING", 
    "absolute_import", 
    "dependency", 
    "getAvailableCoreBonuses", 
    "getAvailableProBonuses", 
    "w2c"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.renewable_subscription.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.renewable_subscription.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.renewable_subscription.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### web.web_client_api.shop.renewable_subscription.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Security and Validation

### web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_wotPlusCtrl", 
    "getSubscriptionInfo", 
    "handleSubscriptionInfoWindow"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin.getSubscriptionInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin.handleSubscriptionInfoWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### web.web_client_api.shop.renewable_subscription.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.WotPlusInfoPageLogger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Store and Purchases

### web.web_client_api.shop.renewable_subscription.WotPlusInfoPageLogger.logInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.WotPlusInfoPageLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Store and Purchases

### web.web_client_api.shop.renewable_subscription.WotPlusInfoPageSource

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

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.WotPlusInfoPageSource._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.renewable_subscription.WotPlusInfoPageSource"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.WotPlusTier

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

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.getAvailableCoreBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (storage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.getAvailableProBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (storage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.renewable_subscription.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

## Relationships

- web.web_client_api.shop.renewable_subscription.WotPlusTier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.renewable_subscription.WotPlusInfoPageLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- web.web_client_api.shop.renewable_subscription.WotPlusInfoPageLogger - **INHERITS** -> uilogging.wot_plus.loggers.SubscriptionsStateMixin (Runtime class __bases__)
- web.web_client_api.shop.renewable_subscription.WotPlusInfoPageLogger - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.WotPlusInfoPageLogger.logInfoPage (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.getStartTime (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.getGoldReserve (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.getState (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.hasSubscription (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.getExpiryTime (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.getTier (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.IWotPlusController - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.shop.renewable_subscription.WotPlusInfoPageSource - **INHERITS** -> enum.Enum (Runtime class __bases__)
- web.web_client_api.shop.renewable_subscription.WotPlusInfoPageSource - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.WotPlusInfoPageSource._member_type_ (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin.getSubscriptionInfo (Runtime class dictionary)
- web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin.handleSubscriptionInfoWindow (Runtime class dictionary)