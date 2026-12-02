# gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter
- **Objects:** 127
- **Updated:** 2026-12-02 11:12:12

## Objects

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BaseStateObserver", 
    "Event", 
    "IGlobalListener", 
    "IWotPlusController", 
    "OptionalDevicesAssistantModel", 
    "OptionalDevicesAssistantPresenter", 
    "OptionalDevicesAssistantView", 
    "PopularLoadoutsTooltip", 
    "QUEUE_TYPE", 
    "R", 
    "ViewComponent", 
    "_OptionalDevicesObserver", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "g_playerEvents", 
    "getLobbyStateMachine", 
    "logging", 
    "renewableSubscriptionsConfigSchema", 
    "typing", 
    "visitor"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController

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

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getOptionalDevicesAssistantPresets", 
    "getOptionalDevicesAssistantPresetsType", 
    "getSelectedPresetType", 
    "getState", 
    "onPresetSelected", 
    "selectedPreset", 
    "setOptionalDevicesAssistantPresets", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.getOptionalDevicesAssistantPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.getOptionalDevicesAssistantPresetsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.getSelectedPresetType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.selectedPreset

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.setOptionalDevicesAssistantPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_OptionalDevicesAssistantPresenter__onConfigModelUpdated", 
    "_OptionalDevicesAssistantPresenter__onEquipEntered", 
    "_OptionalDevicesAssistantPresenter__onVehicleChanged", 
    "_OptionalDevicesAssistantPresenter__validateWotPlusOptDeviseAssistance", 
    "_STATES_OBSERVER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createOptionalDevicesAssistantPanel", 
    "_finalize", 
    "_getEvents", 
    "_removeOptionalDevicesAssistantPanel", 
    "_wotPlusController", 
    "createToolTipContent", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onEquipEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__validateWotPlusOptDeviseAssistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userHasSubscription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._STATES_OBSERVER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._createOptionalDevicesAssistantPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._removeOptionalDevicesAssistantPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_OptionalDevicesAssistantView__createPreset", 
    "_OptionalDevicesAssistantView__isSuitableVehicle", 
    "_OptionalDevicesAssistantView__isVehicleDataAvailable", 
    "_OptionalDevicesAssistantView__onDataChanged", 
    "_OptionalDevicesAssistantView__onPresetSelected", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_comp7onslaughtCtrl", 
    "_fillVehicleLoadoutsData", 
    "_itemsCache", 
    "_queueType", 
    "_removeListeners", 
    "_wotPlusCtrl", 
    "fillModel", 
    "onLoading", 
    "showHiddenState", 
    "showNoDataState", 
    "updateVehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._OptionalDevicesAssistantView__createPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetType, resultType, resultVehicle, loadouts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isVehicleDataAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._OptionalDevicesAssistantView__onDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._OptionalDevicesAssistantView__onPresetSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._fillVehicleLoadoutsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadouts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.showHiddenState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.showNoDataState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.PopularLoadoutsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_PopularLoadoutsTooltip__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "_optionalDevicesResultType", 
    "_vehCompDescr", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.PopularLoadoutsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.PopularLoadoutsTooltip"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.PopularLoadoutsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.PopularLoadoutsTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver"
}

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._logger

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

**Additional Topics:** User Interface, Hangar and Garage, Logging and Diagnostics

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.g_currentVehicle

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

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.g_playerEvents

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

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.renewableSubscriptionsConfigSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

## Relationships

- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver.onExitState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver.isObservingState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver.onEnterState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver.onExitState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver.isObservingState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.BaseStateObserver.onEnterState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter - **EXPOSES_RUNTIME_INSTANCE** -> renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.setOptionalDevicesAssistantPresets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.getSelectedPresetType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.selectedPreset (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.getOptionalDevicesAssistantPresetsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.getOptionalDevicesAssistantPresets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantModel.setState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView - **INHERITS** -> gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._fillVehicleLoadoutsData (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.showHiddenState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._addListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isSuitableVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._OptionalDevicesAssistantView__isVehicleDataAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._OptionalDevicesAssistantView__createPreset (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._OptionalDevicesAssistantView__onPresetSelected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.fillModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.showNoDataState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView._OptionalDevicesAssistantView__onDataChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantView.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._STATES_OBSERVER (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._createOptionalDevicesAssistantPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onEquipEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._removeOptionalDevicesAssistantPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__validateWotPlusOptDeviseAssistance (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.PopularLoadoutsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.PopularLoadoutsTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.PopularLoadoutsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.PopularLoadoutsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.PopularLoadoutsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter - **IMPORTS** -> frameworks_common.state_machine.visitor (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter - **IMPORTS** -> Event (Runtime module namespace reference)