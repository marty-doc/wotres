# gui.platform.products_fetcher.subscriptions.subscriptions_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.platform.products_fetcher.subscriptions.subscriptions_controller
- **Objects:** 103
- **Updated:** 2026-12-02 11:14:57

## Objects

### gui.platform.products_fetcher.subscriptions.subscriptions_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/products_fetcher/subscriptions/subscriptions_controller.pyc

**Documentation:**

Module takes care of subscription products on platform.

To receive product from platform usually we do 2 steps.

1. receive list of products from platform storefront named "player_subscriptions"
2. obtain detailed information per product, link on product detail is stored by product from first request.

For now we support two types of subscriptions Prime Gaming subscription or Wot Plus subscription.
This subscription products are defined with PrimeGamingDescriptor or WotPlusDescriptor.
Descriptors are stored in SubscriptionProductsFetchController._fetchResult.products.
Descriptors have 24 hours cache.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "AsyncReturn", 
    "CURRENT_REALM", 
    "IWGNPGeneralRequestController", 
    "IWotPlusController", 
    "PRIME_GAMING_SUBSCRIPTION_PRODUCT", 
    "PlatformSubscriptionsParams", 
    "PrimeGamingDescriptor", 
    "ProductsFetchController", 
    "RS_TIER", 
    "StatusTypes", 
    "SubscriptionDescriptor", 
    "SubscriptionProductsFetchController", 
    "WOT_PLUS_TIER_TO_DESCRIPTOR_MAP", 
    "WotPlusDescriptor", 
    "WotPlusProDescriptor", 
    "WotPlusTier", 
    "_PlatformProductListParams", 
    "_logger", 
    "dependency", 
    "getLanguageCode", 
    "logging", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Equipment and Consumables, User Interface

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.AsyncReturn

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.CURRENT_REALM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

EU

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWGNPGeneralRequestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getAccountCountry"
  ], 
  "bases": [
    "skeletons.gui.platform.wgnp_controllers.IWGNPRequestController"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWGNPGeneralRequestController.getAccountCountry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWGNPGeneralRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, User Interface, Social Features and Communication

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PRIME_GAMING_SUBSCRIPTION_PRODUCT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

prime_subscription

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PlatformSubscriptionsParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_PlatformSubscriptionsParams__wgnpCountryController", 
    "language", 
    "setCountry", 
    "storefront"
  ], 
  "bases": [
    "gui.platform.products_fetcher.controller._PlatformProductListParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PlatformSubscriptionsParams.setCountry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.PlatformSubscriptionsParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_PrimeGamingDescriptor__PRIME_GAMING_FILTER_STR", 
    "_PrimeGamingDescriptor__eventsCache", 
    "_PrimeGamingDescriptor__offersProvider", 
    "_PrimeGamingDescriptor__twitchFilterFunc", 
    "_onServerSettingsChange", 
    "expirationTime", 
    "getOfferID", 
    "getOfferToken", 
    "getPrimeGamingQuest", 
    "hasDepotRewards", 
    "isRewardsClaimed", 
    "isSubscribed"
  ], 
  "bases": [
    "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor._PrimeGamingDescriptor__twitchFilterFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, q)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor._onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor"
}

**Additional Topics:** XML and Game Configuration, Client-Server Communication, Equipment and Consumables, User Interface

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.expirationTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.getOfferID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.getOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.getPrimeGamingQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.hasDepotRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.isRewardsClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.isSubscribed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_createDescriptors", 
    "_requestProducts", 
    "_webCtrl", 
    "dataGetKey", 
    "defaultProductDescriptor", 
    "downloadRequired", 
    "getProducts", 
    "platformFetchCtx", 
    "platformParams", 
    "productIDToDescriptor", 
    "reset"
  ], 
  "bases": [
    "gui.platform.products_fetcher.controller.FetchController", 
    "skeletons.gui.platform.product_fetch_controller.IProductFetchController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController._createDescriptors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, productsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController._requestProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController.defaultProductDescriptor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController.getProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController.platformFetchCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController.platformParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.RS_TIER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tier

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.StatusTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ADDED", 
    "ADD_NEEDED", 
    "CONFIRMATION_SENT", 
    "CONFIRMED", 
    "PROCESSING", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.StatusTypes._member_type_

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
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.StatusTypes"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_connectionMgr", 
    "_getEvents", 
    "_lobbyContext", 
    "_onServerSettingsChange", 
    "expirationTime", 
    "getOfferID", 
    "getOfferToken", 
    "hasDepotRewards", 
    "isRewardsClaimed", 
    "isSubscribed", 
    "type"
  ], 
  "bases": [
    "gui.platform.products_fetcher.product_descriptor.ProductDescriptor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor._onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor"
}

**Additional Topics:** XML and Game Configuration, Client-Server Communication, Equipment and Consumables, User Interface

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.expirationTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.getOfferID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.getOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.hasDepotRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.isRewardsClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.isSubscribed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SubscriptionProductsFetchController__onWotPlusChanged", 
    "_updateDescriptorsMap", 
    "_wotPlusCtrl", 
    "defaultProductDescriptor", 
    "fini", 
    "init", 
    "platformParams", 
    "productIDToDescriptor"
  ], 
  "bases": [
    "gui.platform.products_fetcher.controller.ProductsFetchController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController._SubscriptionProductsFetchController__onWotPlusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController._updateDescriptorsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController.defaultProductDescriptor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController.platformParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SUBSCRIPTION_TYPE_TO_TIER", 
    "_WOT_PLUS_COMMON_STATE_TO_UI", 
    "_WOT_PLUS_TIER_TO_UI", 
    "_wotPlusCtrl", 
    "expirationTime", 
    "state", 
    "tier", 
    "tierForUi", 
    "type"
  ], 
  "bases": [
    "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor.expirationTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor.tier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor.tierForUi

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusProDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "type"
  ], 
  "bases": [
    "gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusProDescriptor.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusProDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusTier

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller._PlatformProductListParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "additional_data", 
    "category", 
    "country", 
    "language", 
    "product_codes", 
    "response_fields", 
    "response_fields_profile", 
    "setCountry", 
    "setFields", 
    "storefront", 
    "wgid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller._PlatformProductListParams.setCountry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller._PlatformProductListParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller._PlatformProductListParams.setFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller._PlatformProductListParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.subscriptions.subscriptions_controller._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.getLanguageCode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (args=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

## Relationships

- gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusProDescriptor - **INHERITS** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusProDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusProDescriptor.type (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller._PlatformProductListParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller._PlatformProductListParams - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller._PlatformProductListParams.setCountry (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller._PlatformProductListParams - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller._PlatformProductListParams.setFields (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusTier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController - **INHERITS** -> gui.platform.products_fetcher.controller.ProductsFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController.fini (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController._updateDescriptorsMap (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController.defaultProductDescriptor (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController._SubscriptionProductsFetchController__onWotPlusChanged (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController.init (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController.platformParams (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWGNPGeneralRequestController - **INHERITS** -> skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWGNPGeneralRequestController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWGNPGeneralRequestController.getAccountCountry (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor - **INHERITS** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor.state (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor.tier (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor.tierForUi (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor.type (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor.expirationTime (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController - **INHERITS** -> gui.platform.products_fetcher.controller.FetchController (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController - **INHERITS** -> skeletons.gui.platform.product_fetch_controller.IProductFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController.reset (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController._createDescriptors (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController._requestProducts (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController.defaultProductDescriptor (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController.platformParams (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController.platformFetchCtx (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController.getProducts (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getState (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getTier (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor - **INHERITS** -> gui.platform.products_fetcher.product_descriptor.ProductDescriptor (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.isSubscribed (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.hasDepotRewards (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.isRewardsClaimed (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor._getEvents (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.getOfferID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.getOfferToken (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor._onServerSettingsChange (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.expirationTime (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.type (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor - **INHERITS** -> gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.isSubscribed (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.getPrimeGamingQuest (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor._PrimeGamingDescriptor__twitchFilterFunc (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.hasDepotRewards (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.isRewardsClaimed (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.getOfferID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.getOfferToken (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor._onServerSettingsChange (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.expirationTime (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.StatusTypes - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.StatusTypes - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.StatusTypes._member_type_ (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PlatformSubscriptionsParams - **INHERITS** -> gui.platform.products_fetcher.controller._PlatformProductListParams (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PlatformSubscriptionsParams - **DECLARES_METHOD** -> gui.platform.products_fetcher.subscriptions.subscriptions_controller.PlatformSubscriptionsParams.setCountry (Runtime class dictionary)