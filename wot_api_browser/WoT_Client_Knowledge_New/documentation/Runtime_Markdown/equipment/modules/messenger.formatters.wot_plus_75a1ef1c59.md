# messenger.formatters.wot_plus

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.formatters.wot_plus
- **Objects:** 111
- **Updated:** 2026-12-02 11:21:46

## Objects

### messenger.formatters.wot_plus

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/formatters/wot_plus.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "DateTimeFormatsEnum", 
    "GeneralFormatter", 
    "IS_CHINA", 
    "IWotPlusController", 
    "MessageData", 
    "PRO_THRESHOLD_DAYS", 
    "PassiveXPDeactivateDueToPostProgressionFormatter", 
    "PassiveXpActivatedFormatter", 
    "PassiveXpDeactivatedFormatter", 
    "PassiveXpIncompatibleCrewFormatter", 
    "PassiveXpSwitchedFormatter", 
    "ProBoostActivatedFormatter", 
    "ProBoostDeactivatedFormatter", 
    "ProBoostSwitchFormatter", 
    "R", 
    "ServiceChannelFormatter", 
    "WotPlusCoreUnlockedFormatter", 
    "WotPlusExpiredFormatter", 
    "WotPlusPeriodicityEnum", 
    "WotPlusProUnlockedFormatter", 
    "WotPlusRenewedFormatter", 
    "WotPlusSwitchFormatter", 
    "WotPlusTier", 
    "WotPlusUnlockedAwardFormatter", 
    "WotPlusUnlockedFormatter", 
    "WotPlusUpgradeFormatter", 
    "_WotPlusDateTimeFormatter", 
    "_WotPlusPeriodicityTimeFormatter", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_settings", 
    "getRegionalDateTime", 
    "getUserName", 
    "getVehicleNameFromVehicleCD", 
    "getVehicleType", 
    "typing"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.DateTimeFormatsEnum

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

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.DateTimeFormatsEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.DateTimeFormatsEnum"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.GeneralFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getCtx", 
    "getText", 
    "getTitle", 
    "getValues"
  ], 
  "bases": [
    "messenger.formatters.service_channel.SimpleFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.GeneralFormatter.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.GeneralFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.GeneralFormatter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.GeneralFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.wot_plus.GeneralFormatter.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.GeneralFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.GeneralFormatter.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.GeneralFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.IS_CHINA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController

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

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication, Vehicles

### messenger.formatters.wot_plus.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication, Vehicles

### messenger.formatters.wot_plus.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication, Vehicles

### messenger.formatters.wot_plus.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.wot_plus.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Social Features and Communication, Vehicles

### messenger.formatters.wot_plus.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Platform and System Integration

### messenger.formatters.wot_plus.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Social Features and Communication, Vehicles

### messenger.formatters.wot_plus.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.formatters.wot_plus.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Security and Validation, Social Features and Communication

### messenger.formatters.wot_plus.MessageData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MessageData(data, settings)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.wot_plus.MessageData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.MessageData"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.MessageData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MessageData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.MessageData"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.MessageData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MessageData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.MessageData"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.MessageData.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.wot_plus.MessageData"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.MessageData.settings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.wot_plus.MessageData"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.wot_plus.PRO_THRESHOLD_DAYS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

270

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.PassiveXPDeactivateDueToPostProgressionFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getValues"
  ], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### messenger.formatters.wot_plus.PassiveXPDeactivateDueToPostProgressionFormatter.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.PassiveXPDeactivateDueToPostProgressionFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### messenger.formatters.wot_plus.PassiveXpActivatedFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getText"
  ], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.PassiveXpActivatedFormatter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.PassiveXpActivatedFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.wot_plus.PassiveXpDeactivatedFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getText"
  ], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.PassiveXpDeactivatedFormatter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.PassiveXpDeactivatedFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.wot_plus.PassiveXpIncompatibleCrewFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getValues"
  ], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

**Additional Topics:** Crew and Skills, Social Features and Communication

### messenger.formatters.wot_plus.PassiveXpIncompatibleCrewFormatter.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.PassiveXpIncompatibleCrewFormatter"
}

**Additional Topics:** Crew and Skills, Social Features and Communication

### messenger.formatters.wot_plus.PassiveXpSwitchedFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getValues"
  ], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.PassiveXpSwitchedFormatter.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.PassiveXpSwitchedFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.ProBoostActivatedFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getValues"
  ], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.ProBoostActivatedFormatter.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.ProBoostActivatedFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.ProBoostDeactivatedFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getValues"
  ], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.ProBoostDeactivatedFormatter.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.ProBoostDeactivatedFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.ProBoostSwitchFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getValues"
  ], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.ProBoostSwitchFormatter.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.ProBoostSwitchFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.R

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

**Additional Topics:** XML and Game Configuration, Resources and Configuration, Social Features and Communication

### messenger.formatters.wot_plus.ServiceChannelFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getGuiSettings", 
    "canBeEmpty", 
    "format", 
    "isAsync", 
    "isNotify"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.ServiceChannelFormatter._getGuiSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.ServiceChannelFormatter"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.wot_plus.ServiceChannelFormatter.canBeEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.ServiceChannelFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.ServiceChannelFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.ServiceChannelFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.ServiceChannelFormatter.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.ServiceChannelFormatter"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.formatters.wot_plus.ServiceChannelFormatter.isNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.ServiceChannelFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.wot_plus.WotPlusCoreUnlockedFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getPeriodicityMessageText"
  ], 
  "bases": [
    "messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.WotPlusCoreUnlockedFormatter._getPeriodicityMessageText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.WotPlusCoreUnlockedFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication, Timers and Scheduling

### messenger.formatters.wot_plus.WotPlusExpiredFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getTitle"
  ], 
  "bases": [
    "messenger.formatters.wot_plus._WotPlusDateTimeFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.WotPlusExpiredFormatter.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.WotPlusExpiredFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.WotPlusPeriodicityEnum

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

**Additional Topics:** Social Features and Communication, Timers and Scheduling

### messenger.formatters.wot_plus.WotPlusPeriodicityEnum._member_type_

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
  "owner_class": "messenger.formatters.wot_plus.WotPlusPeriodicityEnum"
}

**Additional Topics:** Localization and Text, Social Features and Communication, Timers and Scheduling

### messenger.formatters.wot_plus.WotPlusProUnlockedFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getPeriodicityMessageText"
  ], 
  "bases": [
    "messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.WotPlusProUnlockedFormatter._getPeriodicityMessageText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.WotPlusProUnlockedFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication, Timers and Scheduling

### messenger.formatters.wot_plus.WotPlusRenewedFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getPeriodicityMessageText", 
    "getText", 
    "getTitle"
  ], 
  "bases": [
    "messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.WotPlusRenewedFormatter._getPeriodicityMessageText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.WotPlusRenewedFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication, Timers and Scheduling

### messenger.formatters.wot_plus.WotPlusRenewedFormatter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.WotPlusRenewedFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.wot_plus.WotPlusRenewedFormatter.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.WotPlusRenewedFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.WotPlusSwitchFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.WotPlusSwitchFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, template, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.WotPlusSwitchFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.WotPlusTier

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

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.WotPlusUnlockedAwardFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.WotPlusUnlockedAwardFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.WotPlusUnlockedAwardFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.WotPlusUnlockedFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getPeriodicityMessageText"
  ], 
  "bases": [
    "messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.WotPlusUnlockedFormatter._getPeriodicityMessageText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.WotPlusUnlockedFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication, Timers and Scheduling

### messenger.formatters.wot_plus.WotPlusUpgradeFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getText", 
    "getTitle"
  ], 
  "bases": [
    "messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.WotPlusUpgradeFormatter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.WotPlusUpgradeFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.wot_plus.WotPlusUpgradeFormatter.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus.WotPlusUpgradeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus._WotPlusDateTimeFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getConvertedDateTime", 
    "_wotPlusCtrl"
  ], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus._WotPlusDateTimeFormatter._getConvertedDateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus._WotPlusDateTimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getPeriodicityMessageText", 
    "getText"
  ], 
  "bases": [
    "messenger.formatters.wot_plus._WotPlusDateTimeFormatter"
  ]
}

**Additional Topics:** Social Features and Communication, Timers and Scheduling

### messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter._getPeriodicityMessageText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication, Timers and Scheduling

### messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication, Timers and Scheduling

### messenger.formatters.wot_plus.getRegionalDateTime

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.getUserName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.wot_plus.getVehicleNameFromVehicleCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (message, messageDataKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Vehicles

### messenger.formatters.wot_plus.getVehicleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Vehicles

## Relationships

- messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter - **INHERITS** -> messenger.formatters.wot_plus._WotPlusDateTimeFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter._getPeriodicityMessageText (Runtime class dictionary)
- messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter.getText (Runtime class dictionary)
- messenger.formatters.wot_plus.PassiveXpSwitchedFormatter - **INHERITS** -> messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.PassiveXpSwitchedFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.PassiveXpSwitchedFormatter.getValues (Runtime class dictionary)
- messenger.formatters.wot_plus._WotPlusDateTimeFormatter - **INHERITS** -> messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus._WotPlusDateTimeFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus._WotPlusDateTimeFormatter._getConvertedDateTime (Runtime class dictionary)
- messenger.formatters.wot_plus.WotPlusTier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.wot_plus.ProBoostActivatedFormatter - **INHERITS** -> messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.ProBoostActivatedFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.ProBoostActivatedFormatter.getValues (Runtime class dictionary)
- messenger.formatters.wot_plus.DateTimeFormatsEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- messenger.formatters.wot_plus.DateTimeFormatsEnum - **DECLARES_METHOD** -> messenger.formatters.wot_plus.DateTimeFormatsEnum._member_type_ (Runtime class dictionary)
- messenger.formatters.wot_plus.WotPlusProUnlockedFormatter - **INHERITS** -> messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.WotPlusProUnlockedFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.WotPlusProUnlockedFormatter._getPeriodicityMessageText (Runtime class dictionary)
- messenger.formatters.wot_plus.WotPlusSwitchFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.WotPlusSwitchFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.WotPlusSwitchFormatter.format (Runtime class dictionary)
- messenger.formatters.wot_plus - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- messenger.formatters.wot_plus.PassiveXpActivatedFormatter - **INHERITS** -> messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.PassiveXpActivatedFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.PassiveXpActivatedFormatter.getText (Runtime class dictionary)
- messenger.formatters.wot_plus.WotPlusUnlockedFormatter - **INHERITS** -> messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.WotPlusUnlockedFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.WotPlusUnlockedFormatter._getPeriodicityMessageText (Runtime class dictionary)
- messenger.formatters.wot_plus.WotPlusUpgradeFormatter - **INHERITS** -> messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.WotPlusUpgradeFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.WotPlusUpgradeFormatter.getTitle (Runtime class dictionary)
- messenger.formatters.wot_plus.WotPlusUpgradeFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.WotPlusUpgradeFormatter.getText (Runtime class dictionary)
- messenger.formatters.wot_plus.GeneralFormatter - **INHERITS** -> messenger.formatters.service_channel.SimpleFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.GeneralFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.GeneralFormatter.getCtx (Runtime class dictionary)
- messenger.formatters.wot_plus.GeneralFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.GeneralFormatter.getTitle (Runtime class dictionary)
- messenger.formatters.wot_plus.GeneralFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.GeneralFormatter.getText (Runtime class dictionary)
- messenger.formatters.wot_plus.GeneralFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.GeneralFormatter.getValues (Runtime class dictionary)
- messenger.formatters.wot_plus.WotPlusUnlockedAwardFormatter - **INHERITS** -> messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.WotPlusUnlockedAwardFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.WotPlusUnlockedAwardFormatter.format (Runtime class dictionary)
- messenger.formatters.wot_plus.WotPlusPeriodicityEnum - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- messenger.formatters.wot_plus.WotPlusPeriodicityEnum - **DECLARES_METHOD** -> messenger.formatters.wot_plus.WotPlusPeriodicityEnum._member_type_ (Runtime class dictionary)
- messenger.formatters.wot_plus.WotPlusRenewedFormatter - **INHERITS** -> messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.WotPlusRenewedFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.WotPlusRenewedFormatter._getPeriodicityMessageText (Runtime class dictionary)
- messenger.formatters.wot_plus.WotPlusRenewedFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.WotPlusRenewedFormatter.getTitle (Runtime class dictionary)
- messenger.formatters.wot_plus.WotPlusRenewedFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.WotPlusRenewedFormatter.getText (Runtime class dictionary)
- messenger.formatters.wot_plus.PassiveXpIncompatibleCrewFormatter - **INHERITS** -> messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.PassiveXpIncompatibleCrewFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.PassiveXpIncompatibleCrewFormatter.getValues (Runtime class dictionary)
- messenger.formatters.wot_plus.WotPlusExpiredFormatter - **INHERITS** -> messenger.formatters.wot_plus._WotPlusDateTimeFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.WotPlusExpiredFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.WotPlusExpiredFormatter.getTitle (Runtime class dictionary)
- messenger.formatters.wot_plus.ServiceChannelFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.wot_plus.ServiceChannelFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- messenger.formatters.wot_plus.ServiceChannelFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- messenger.formatters.wot_plus.ServiceChannelFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.ServiceChannelFormatter.format (Runtime class dictionary)
- messenger.formatters.wot_plus.ServiceChannelFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- messenger.formatters.wot_plus.ServiceChannelFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.getStartTime (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.getGoldReserve (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.getState (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.hasSubscription (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.getExpiryTime (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.getTier (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController - **DECLARES_METHOD** -> messenger.formatters.wot_plus.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- messenger.formatters.wot_plus.PassiveXpDeactivatedFormatter - **INHERITS** -> messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.PassiveXpDeactivatedFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.PassiveXpDeactivatedFormatter.getText (Runtime class dictionary)
- messenger.formatters.wot_plus.ProBoostDeactivatedFormatter - **INHERITS** -> messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.ProBoostDeactivatedFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.ProBoostDeactivatedFormatter.getValues (Runtime class dictionary)
- messenger.formatters.wot_plus - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- messenger.formatters.wot_plus.WotPlusCoreUnlockedFormatter - **INHERITS** -> messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.WotPlusCoreUnlockedFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.WotPlusCoreUnlockedFormatter._getPeriodicityMessageText (Runtime class dictionary)
- messenger.formatters.wot_plus.PassiveXPDeactivateDueToPostProgressionFormatter - **INHERITS** -> messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.PassiveXPDeactivateDueToPostProgressionFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.PassiveXPDeactivateDueToPostProgressionFormatter.getValues (Runtime class dictionary)
- messenger.formatters.wot_plus - **IMPORTS** -> typing (Runtime module namespace reference)
- messenger.formatters.wot_plus.MessageData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.formatters.wot_plus.MessageData - **DECLARES_PROPERTY** -> messenger.formatters.wot_plus.MessageData.settings (Runtime property descriptor)
- messenger.formatters.wot_plus.MessageData - **DECLARES_METHOD** -> messenger.formatters.wot_plus.MessageData._make (Runtime class dictionary)
- messenger.formatters.wot_plus.MessageData - **DECLARES_METHOD** -> messenger.formatters.wot_plus.MessageData._replace (Runtime class dictionary)
- messenger.formatters.wot_plus.MessageData - **DECLARES_METHOD** -> messenger.formatters.wot_plus.MessageData._asdict (Runtime class dictionary)
- messenger.formatters.wot_plus.MessageData - **DECLARES_PROPERTY** -> messenger.formatters.wot_plus.MessageData.data (Runtime property descriptor)
- messenger.formatters.wot_plus.ProBoostSwitchFormatter - **INHERITS** -> messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.ProBoostSwitchFormatter - **DECLARES_METHOD** -> messenger.formatters.wot_plus.ProBoostSwitchFormatter.getValues (Runtime class dictionary)