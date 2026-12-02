# gui.impl.lobby.crew.crew_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.lobby.crew.crew_helpers
- **Objects:** 55
- **Updated:** 2026-12-02 11:11:23

## Objects

### gui.impl.lobby.crew.crew_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/crew_helpers/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "IItemsCache", 
    "IWotPlusController", 
    "_getVehicleFromTankman", 
    "_logger", 
    "getTankmanCrewAssistOrderSets", 
    "logging", 
    "model_setters", 
    "quick_training_selection_data", 
    "replace_none_kwargs", 
    "skill_formatters", 
    "skill_helpers", 
    "skill_model_setup", 
    "sort_helpers", 
    "stepper_calculator", 
    "tankmanHasCrewAssistOrderSets", 
    "tankman_helpers", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.impl.lobby.crew.crew_helpers._getVehicleFromTankman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.impl.lobby.crew.crew_helpers.getTankmanCrewAssistOrderSets

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.replace_none_kwargs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.tankmanHasCrewAssistOrderSets

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- gui.impl.lobby.crew.crew_helpers - **IMPORTS** -> gui.impl.lobby.crew.crew_helpers.skill_formatters (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers - **IMPORTS** -> gui.impl.lobby.crew.crew_helpers.sort_helpers (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers.replace_none_kwargs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.crew.crew_helpers - **IMPORTS** -> gui.impl.lobby.crew.crew_helpers.model_setters (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers - **IMPORTS** -> gui.impl.lobby.crew.crew_helpers.stepper_calculator (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers - **IMPORTS** -> gui.impl.lobby.crew.crew_helpers.skill_model_setup (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers - **IMPORTS** -> gui.impl.lobby.crew.crew_helpers.tankman_helpers (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers - **IMPORTS** -> gui.impl.lobby.crew.crew_helpers.skill_helpers (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers - **IMPORTS** -> gui.impl.lobby.crew.crew_helpers.quick_training_selection_data (Runtime module namespace reference)