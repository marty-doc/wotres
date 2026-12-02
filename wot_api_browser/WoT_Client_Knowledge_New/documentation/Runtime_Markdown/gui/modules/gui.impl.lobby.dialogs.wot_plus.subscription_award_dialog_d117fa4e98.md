# gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog
- **Objects:** 180
- **Updated:** 2026-12-02 11:11:51

## Objects

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/dialogs/wot_plus/subscription_award_dialog.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "BG_IMAGE_RESOURCE_BY_TIER", 
    "BaseDialog", 
    "ButtonType", 
    "DateTimeFormatsEnum", 
    "Dict", 
    "IS_CHINA", 
    "ISystemMessages", 
    "IWotPlusController", 
    "List", 
    "MonoDialogTemplateViewModel", 
    "PERIODICITY_TO_RESOURCE", 
    "PRO_THRESHOLD_DAYS", 
    "R", 
    "SCH_CLIENT_MSG_TYPE", 
    "SOUNDS", 
    "SYS_MESSAGE_TYPE", 
    "SubscriptionAwardDialog", 
    "SubscriptionSettingsStorage", 
    "TYPE_CHECKING", 
    "WWISE", 
    "WotPlusInfoPageSource", 
    "WotPlusPeriodicityEnum", 
    "WotPlusTier", 
    "backport", 
    "dependency", 
    "getAvailableCoreBonuses", 
    "getDefaultBonusPacker", 
    "getRegionalDateTime", 
    "getUniqueAvailableProBonuses", 
    "json", 
    "showWotPlusInfoPage"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BACKGROUND_IMAGE", 
    "DEFAULT_DIMMER_ALPHA", 
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addButton", 
    "_buildButton", 
    "_dumpContentParams", 
    "_dumpResourcesParams", 
    "_getEvents", 
    "_onAction", 
    "_onLoading", 
    "_setButtons", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog.VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog"
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._addButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, monoButton)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._buildButton

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._dumpContentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._dumpResourcesParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._setButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog"
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ButtonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CUSTOM", 
    "PRIMARY", 
    "SECONDARY", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ButtonType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ButtonType"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.DateTimeFormatsEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "DAYMONTHABBREVIATED", 
    "DAYMONTHABBREVIATEDTIME", 
    "DAYMONTHFULL", 
    "DAYMONTHFULLTIME", 
    "DAYMONTHNUMERIC", 
    "FULLDATE", 
    "FULLDATETIME", 
    "FULLTIME", 
    "SHORTDATE", 
    "SHORTDATETIME", 
    "SHORTTIME", 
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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.DateTimeFormatsEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.DateTimeFormatsEnum"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.Dict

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.Dict"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IS_CHINA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController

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

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Security and Validation

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.List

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.List"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ACTION_CANCEL", 
    "ACTION_CLOSE", 
    "ACTION_CONFIRM", 
    "ACTION_ESCAPE", 
    "ACTION_SECONDARY", 
    "ACTION_SPACE", 
    "_initialize", 
    "getBackgroundImage", 
    "getButtons", 
    "getButtonsType", 
    "getContent", 
    "getContentType", 
    "getDimmerAlpha", 
    "getResources", 
    "getResourcesType", 
    "onAction", 
    "setBackgroundImage", 
    "setButtons", 
    "setContent", 
    "setDimmerAlpha", 
    "setResources"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getButtonsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getContentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getDimmerAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel"
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getResourcesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel"
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.setBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.setButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.setContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.setDimmerAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.setResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel"
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.PRO_THRESHOLD_DAYS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

270

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SCH_CLIENT_MSG_TYPE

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SOUNDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "INFO_PAGE_NAME", 
    "OVERLAY_HANGAR_GENERAL", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "VEHICLE_RENTAL_PAGE_NAME"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_SubscriptionAwardDialog__buildBenefits", 
    "_SubscriptionAwardDialog__buildWotPlusCoreContent", 
    "_SubscriptionAwardDialog__buildWotPlusCoreResources", 
    "_SubscriptionAwardDialog__buildWotPlusProContent", 
    "_SubscriptionAwardDialog__buildWotPlusProResources", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buildContentParams", 
    "_buildResourcesParams", 
    "_finalize", 
    "_onAction", 
    "_onInfo", 
    "_onLoading", 
    "_sendNotificationsOnClose", 
    "_setButtons", 
    "_systemMessages", 
    "_wotPlusCtrl"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._SubscriptionAwardDialog__buildBenefits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, benefitsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusCoreContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusCoreResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusProContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusProResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._buildContentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockedTier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._buildResourcesParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockedTier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._onInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._sendNotificationsOnClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._setButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage._getCurrentTierSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage._getEnabledTierSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage._getFeatureAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage._getSpecificTierSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getAdditionalXPBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getAdditionalXPBonusCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getAllProductCodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getBadgesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getBattleBonusesFeatureFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getBattlePassVehiclePointsListForMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getBestBattlePassBonusTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getCrewXPPerMinute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getDailyAttendanceQuestPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getDefCrewXPPerMinute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getEnabledBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getExcludedMapsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getExclusiveVehicleConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Vehicles, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getExclusiveVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getGoldReserveGain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleType, battleModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getMaxGoldReserveCapacity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProBoostApplicableVehiclesLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProBoostBonusFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProBoostCompatibleVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProBoostCooldown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProBoostExcludedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProductCodesForTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getTierAvailableFeatures

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.hasVehicleProBoostExcludedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isAdditionalXPBonusAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isAdditionalXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBadgesAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBadgesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBattleBonusesAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBattleBonusesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBattlePassBonusIncludedInAnyTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBattlePassFeatureAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBattlePassFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isCrewAssistantAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isCrewAssistantEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isDailyAttendanceFeatureAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isDailyAttendanceFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isEnabledForSteam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isExcludedMapFeatureAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isExcludedMapFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isExclusiveVehicleAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isExclusiveVehicleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isFreeEquipmentDemountingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isFreeEquipmentDemountingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isGoldReserveFeatureAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isGoldReserveFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isOptionalDevicesAssistantAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isOptionalDevicesAssistantEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isPassiveCrewXPAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isPassiveCrewXPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isProBoostFeatureAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isProBoostFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isProductEnabledForSteam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isRenewableSubscriptionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isServiceRecordCustomizationAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isServiceRecordCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isVehicleProBoostCompatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.iterTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.reverseIterTiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.updateTierID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.WotPlusInfoPageSource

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.WotPlusInfoPageSource._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.WotPlusInfoPageSource"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.WotPlusPeriodicityEnum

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

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.WotPlusPeriodicityEnum._member_type_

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
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.WotPlusPeriodicityEnum"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Timers and Scheduling

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.WotPlusTier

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.getAvailableCoreBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (storage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.getDefaultBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.getRegionalDateTime

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.getUniqueAvailableProBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (storage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.showWotPlusInfoPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.WotPlusTier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog - **INHERITS** -> gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._finalize (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._buildContentParams (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusProContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._onAction (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._buildResourcesParams (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusCoreContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._sendNotificationsOnClose (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._onInfo (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusProResources (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusCoreResources (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._SubscriptionAwardDialog__buildBenefits (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionAwardDialog._setButtons (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getButtons (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.setBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getResourcesType (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getDimmerAlpha (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getContentType (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.setDimmerAlpha (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.setResources (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.setContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getButtonsType (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.setButtons (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.MonoDialogTemplateViewModel.getResources (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.List - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.List._gorg (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.DateTimeFormatsEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.DateTimeFormatsEnum - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.DateTimeFormatsEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ButtonType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ButtonType - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ButtonType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.Dict - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.Dict._gorg (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages.init (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages.proto (Runtime property descriptor)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages.destroy (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SCH_CLIENT_MSG_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SOUNDS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.WotPlusPeriodicityEnum - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.WotPlusPeriodicityEnum - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.WotPlusPeriodicityEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.WotPlusInfoPageSource - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.WotPlusInfoPageSource - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.WotPlusInfoPageSource._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isRenewableSubscriptionEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage._getCurrentTierSettings (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getDefCrewXPPerMinute (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isProBoostFeatureAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isFreeEquipmentDemountingEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isCrewAssistantAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getBadgesConfig (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isCrewAssistantEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getAdditionalXPBonusConfig (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProBoostBonusFactors (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isGoldReserveFeatureAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage._getFeatureAvailability (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBadgesEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isPassiveCrewXPEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage._getSpecificTierSettings (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.reverseIterTiers (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBattleBonusesEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isExclusiveVehicleEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBattlePassBonusIncludedInAnyTier (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBattleBonusesAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getMaxGoldReserveCapacity (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProBoostExcludedTags (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBattlePassFeatureEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isServiceRecordCustomizationEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getGoldReserveGain (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isProBoostFeatureEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getExclusiveVehiclesCount (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getAllProductCodes (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getEnabledBadges (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isServiceRecordCustomizationAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isDailyAttendanceFeatureAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isExclusiveVehicleAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProductCodesForTier (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.hasVehicleProBoostExcludedTags (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getCrewXPPerMinute (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isFreeEquipmentDemountingAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProBoostCooldown (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isAdditionalXPBonusEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getDailyAttendanceQuestPrefix (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBadgesAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProBoostApplicableVehiclesLimit (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.iterTier (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getBattlePassVehiclePointsListForMode (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getBestBattlePassBonusTier (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getProBoostCompatibleVehicles (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isVehicleProBoostCompatible (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isDailyAttendanceFeatureEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.updateTierID (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isExcludedMapFeatureAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage._getEnabledTierSettings (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isAdditionalXPBonusAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getBattleBonusesFeatureFactors (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getExclusiveVehicleConfig (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getAdditionalXPBonusCount (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isPassiveCrewXPAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isProductEnabledForSteam (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isEnabledForSteam (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getTierAvailableFeatures (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isOptionalDevicesAssistantEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isGoldReserveFeatureEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.getExcludedMapsCount (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isExcludedMapFeatureEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isOptionalDevicesAssistantAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.SubscriptionSettingsStorage.isBattlePassFeatureAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog - **IMPORTS** -> json (Runtime module namespace reference)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._setButtons (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._dumpResourcesParams (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._buildButton (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._addButton (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._getEvents (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog.VIEW_MODEL (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._dumpContentParams (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.wot_plus.subscription_award_dialog.BaseDialog._onAction (Runtime class dictionary)