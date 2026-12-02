# gui.game_control.wot_plus.service_record_customization.service_record_customization

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/gui.game_control.wot_plus.service_record_customization.service_record_customization
- **Objects:** 122
- **Updated:** 2026-12-02 11:05:36

## Objects

### gui.game_control.wot_plus.service_record_customization.service_record_customization

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/wot_plus/service_record_customization/service_record_customization.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "BigWorld", 
    "CachePrefetchResult", 
    "CacheStates", 
    "CdnResourcesCacheManager", 
    "IWotPlusController", 
    "LocalResourceCacheManager", 
    "PluginResult", 
    "Processor", 
    "ServiceRecordAssetManager", 
    "ServiceRecordProcessor", 
    "SyncValidator", 
    "_AssetExistenceValidator", 
    "_HasWotPlusValidator", 
    "_IsSRCustomizationEnabledValidator", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "dependency", 
    "logging", 
    "makeError", 
    "makeSuccess", 
    "partial", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CachePrefetchResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "BUSY", 
    "CACHE_SYNC_TIMEOUT", 
    "CLOSED", 
    "FAIL", 
    "MGR_SYNC_TIMEOUT", 
    "RESTART", 
    "SUCCESS", 
    "WRONG_CONFIG"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CacheStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "INITIALIZED", 
    "SYNCED", 
    "SYNCING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_CDN_CACHE_DIR", 
    "_CDN_WORKERS", 
    "_REQUEST_TIMEOUT", 
    "_createCache", 
    "getBackground", 
    "getBackgrounds", 
    "getConfigModel", 
    "getDownloadedBackgroundIDs", 
    "getDownloadedBackgrounds", 
    "getDownloadedRibbonIDs", 
    "getDownloadedRibbons", 
    "getRibbon", 
    "getRibbons", 
    "isCacheReady", 
    "registerCaller"
  ], 
  "bases": [
    "web.cache.web_cache.BaseExternalCacheManager", 
    "gui.game_control.wot_plus.service_record_customization.IResourceCacheManager"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager._createCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getBackgrounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getConfigModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

**Additional Topics:** Resources and Configuration

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getDownloadedBackgroundIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getDownloadedBackgrounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getDownloadedRibbonIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getDownloadedRibbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getRibbon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getRibbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.isCacheReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.registerCaller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, caller, timeout)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_createCache", 
    "getBackground", 
    "getBackgrounds", 
    "getConfigModel", 
    "getDownloadedBackgroundIDs", 
    "getDownloadedBackgrounds", 
    "getDownloadedRibbonIDs", 
    "getDownloadedRibbons", 
    "getRibbon", 
    "getRibbons", 
    "isCacheReady", 
    "isSynced", 
    "isSyncing", 
    "registerCaller", 
    "sync"
  ], 
  "bases": [
    "gui.game_control.wot_plus.service_record_customization.IResourceCacheManager"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager._createCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getBackgrounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getConfigModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getDownloadedBackgroundIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getDownloadedBackgrounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getDownloadedRibbonIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getDownloadedRibbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getRibbon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getRibbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.isCacheReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.isSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.registerCaller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, caller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.sync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PluginResult(success, errorMsg, ctx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "errorMsg", 
    "success"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PluginResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PluginResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult.errorMsg

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult.success

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._Processor__confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._Processor__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._getResCodeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, baseHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor.addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor.addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugins)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor.getPluginsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager._onSyncFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getDownloadedBackgroundIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getDownloadedBackgrounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getDownloadedRibbonIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getDownloadedRibbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getRibbon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.isSyncing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.isUsingOfflineMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.sync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_request", 
    "_wotPlusCtrl"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.SyncValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_validate", 
    "validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.ProcessorPlugin"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.SyncValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.SyncValidator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.SyncValidator.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.SyncValidator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization._AssetExistenceValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization._AssetExistenceValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization._AssetExistenceValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Security and Validation

### gui.game_control.wot_plus.service_record_customization.service_record_customization._HasWotPlusValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate", 
    "_wotPlusCtrl"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization._HasWotPlusValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization._HasWotPlusValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Security and Validation

### gui.game_control.wot_plus.service_record_customization.service_record_customization._IsSRCustomizationEnabledValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate", 
    "_wotPlusCtrl"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization._IsSRCustomizationEnabledValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization._IsSRCustomizationEnabledValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Security and Validation

### gui.game_control.wot_plus.service_record_customization.service_record_customization._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Logging and Diagnostics

### gui.game_control.wot_plus.service_record_customization.service_record_customization.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.makeError

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.makeSuccess

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (**kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.service_record_customization.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

## Relationships

- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor.getPluginsByType (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._Processor__validate (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._request (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor.addPlugin (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._successHandler (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._errorHandler (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor.request (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor.addPlugins (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._Processor__confirm (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._getResCodeHandler (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._response (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization._HasWotPlusValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization._HasWotPlusValidator - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization._HasWotPlusValidator._validate (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager - **INHERITS** -> web.cache.web_cache.BaseExternalCacheManager (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager - **INHERITS** -> gui.game_control.wot_plus.service_record_customization.IResourceCacheManager (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getConfigModel (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager._createCache (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getBackground (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getDownloadedRibbonIDs (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getDownloadedRibbons (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getRibbon (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getDownloadedBackgrounds (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.isCacheReady (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getDownloadedBackgroundIDs (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.registerCaller (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getBackgrounds (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getRibbons (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CacheStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.SyncValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.ProcessorPlugin (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.SyncValidator - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.SyncValidator._validate (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.SyncValidator - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.SyncValidator.validate (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult.success (Runtime property descriptor)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult._make (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult.errorMsg (Runtime property descriptor)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult.ctx (Runtime property descriptor)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult._replace (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult._asdict (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CachePrefetchResult - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager - **INHERITS** -> gui.game_control.wot_plus.service_record_customization.IResourceCacheManager (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getConfigModel (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager._createCache (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.sync (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.isSyncing (Runtime property descriptor)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getBackground (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getDownloadedRibbonIDs (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getDownloadedRibbons (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getRibbon (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getDownloadedBackgrounds (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.isSynced (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.isCacheReady (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getDownloadedBackgroundIDs (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.registerCaller (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getBackgrounds (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getRibbons (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization._AssetExistenceValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization._AssetExistenceValidator - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization._AssetExistenceValidator._validate (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getRibbon (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getDownloadedBackgrounds (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.clear (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.sync (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.isUsingOfflineMode (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager._onSyncFinished (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getDownloadedBackgroundIDs (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.init (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.isSyncing (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getDownloadedRibbonIDs (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getDownloadedRibbons (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getBackground (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.service_record_customization._IsSRCustomizationEnabledValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization._IsSRCustomizationEnabledValidator - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization._IsSRCustomizationEnabledValidator._validate (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordProcessor - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordProcessor._request (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getState (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getTier (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)