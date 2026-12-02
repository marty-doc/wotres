# gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager
- **Objects:** 113
- **Updated:** 2026-12-02 11:05:35

## Objects

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/wot_plus/cgf_components/pro_boost_effect_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "Callable", 
    "CallbackDelayer", 
    "Dict", 
    "EVENT_BUS_SCOPE", 
    "IGuiLoader", 
    "IWotPlusController", 
    "List", 
    "Math", 
    "Optional", 
    "PRO_BOOSTED_VEHICLE", 
    "PRO_BOOST_PDATA_KEY", 
    "ProBoostEffectsConfigComponent", 
    "ProBoostUtils", 
    "Set", 
    "TYPE_CHECKING", 
    "Tuple", 
    "WindowStatus", 
    "WotPlusProBoostModule", 
    "WotPlusProBoostSystem", 
    "_ACTIVATION_TIMEOUT", 
    "_ACTIVATION_WAIT_LIMIT", 
    "_DEFAULT_ACTIVATION_PREFAB", 
    "_DEFAULT_DEACTIVATION_PREFAB", 
    "_EFFECT_CREATION_TIMEOUT", 
    "_EffectRole", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventBus", 
    "isInHangarState", 
    "logging", 
    "partial", 
    "registerModule"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Callable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Callable"
}

**Additional Topics:** Client-Server Communication, Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer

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

**Additional Topics:** Client-Server Communication, Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Visual Effects, Entities and Components

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Dict"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController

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

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, Vehicles

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, Platform and System Integration

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Crew and Skills, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, Vehicles

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Visual Effects

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Visual Effects

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, Vehicles

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, Resources and Configuration

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Vehicles, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Crew and Skills, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Visual Effects

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Crew and Skills, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Crew and Skills, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, Missions and Objectives

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, Platform and System Integration

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, Platform and System Integration

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Crew and Skills, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController"
}

**Additional Topics:** Entities and Components, Crew and Skills, Visual Effects, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.List"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.PRO_BOOSTED_VEHICLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehInvID

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Vehicles

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.PRO_BOOST_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wotPlusProBoost

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.ProBoostEffectsConfigComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "activationPrefab", 
    "category", 
    "deactivationPrefab", 
    "domain", 
    "editorTitle", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.ProBoostUtils

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_QUEUE_TYPE_TO_ARENA_BONUS_TYPES", 
    "isGameModeCompatibleForProBoost"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.ProBoostUtils.isGameModeCompatibleForProBoost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.ProBoostUtils"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Set

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Set._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Set"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Tuple"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WindowStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostModule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "components", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ConfigActivated", 
    "ConfigDeactivated", 
    "Reactions", 
    "_WotPlusProBoostSystem__toggleEffects", 
    "_activateEffect", 
    "_activateEffectOnVehicleReady", 
    "_deactivateEffect", 
    "_effectPaths", 
    "_loadEffect", 
    "_loadPrefabWithCallback", 
    "_onConfigChanged", 
    "_onControllerDataChanged", 
    "_onPrbSwitch", 
    "_onPrefabLoaded", 
    "_onWindowStatusChanged", 
    "_prefabPath", 
    "_removeEffects", 
    "_syncCreatedEffects", 
    "_uiLoader", 
    "_wotPlusCtrl", 
    "isCurrentVehicleAvailableAndBoosted", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._WotPlusProBoostSystem__toggleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleToShow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._activateEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._activateEffectOnVehicleReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._deactivateEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._effectPaths

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, File System and Packages

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._loadEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._loadPrefabWithCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefab, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem"
}

**Additional Topics:** Client-Server Communication, Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._onConfigChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._onControllerDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, Platform and System Integration

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._onPrbSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._onPrefabLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem"
}

**Additional Topics:** Platform and System Integration

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._prefabPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, File System and Packages

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._removeEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._syncCreatedEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem"
}

**Additional Topics:** Client-Server Communication, Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem.isCurrentVehicleAvailableAndBoosted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager._ACTIVATION_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Timers and Scheduling

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager._ACTIVATION_WAIT_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager._DEFAULT_ACTIVATION_PREFAB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

content/CGFPrefabs/Lobby/proboost_activation.prefab

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager._DEFAULT_DEACTIVATION_PREFAB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

content/CGFPrefabs/Lobby/proboost_deactivation.prefab

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager._EFFECT_CREATION_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Timers and Scheduling

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager._EffectRole

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVATION", 
    "DEACTIVATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager._logger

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

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Logging and Diagnostics

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.g_currentVehicle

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

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Vehicles

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.isInHangarState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.partial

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

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.registerModule

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

## Relationships

- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager._EffectRole - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.scale (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.formatters (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.fini (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.init (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.tutorial (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.List - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.List._gorg (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostModule - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer.destroy (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Dict - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Dict._gorg (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._WotPlusProBoostSystem__toggleEffects (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._loadPrefabWithCallback (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._onPrbSwitch (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._syncCreatedEffects (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._onControllerDataChanged (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem.update (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._loadEffect (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._effectPaths (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem.onMappingLoaded (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._activateEffect (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._onPrefabLoaded (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem.isCurrentVehicleAvailableAndBoosted (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._deactivateEffect (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem.onMappingUnloaded (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._activateEffectOnVehicleReady (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._onConfigChanged (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._onWindowStatusChanged (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._removeEffects (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._prefabPath (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager - **IMPORTS** -> CGF (Runtime module namespace reference)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.ProBoostEffectsConfigComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Set - **INHERITS** -> __builtin__.set (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Set - **INHERITS** -> typing.MutableSet (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Set - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Set._gorg (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.ProBoostUtils - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.ProBoostUtils - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.ProBoostUtils.isGameModeCompatibleForProBoost (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Tuple - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Tuple._gorg (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getState (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getTier (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Callable - **DECLARES_METHOD** -> gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Callable._gorg (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)