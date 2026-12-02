# gui.battle_results.presenters.packers.economics.value_extractors

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.presenters.packers.economics.value_extractors
- **Objects:** 81
- **Updated:** 2026-12-02 11:04:34

## Objects

### gui.battle_results.presenters.packers.economics.value_extractors

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/presenters/packers/economics/value_extractors.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "FairplayViolationType", 
    "IWotPlusController", 
    "_getBaseAccountFactor", 
    "_getPremiumAccountFactor", 
    "_getViolationPercent", 
    "dependency", 
    "getAfkViolation", 
    "getBaseAccountEarnedValue", 
    "getBaseAccountEventValue", 
    "getBaseAccountSquadXp", 
    "getBaseAccountSquadXpPenalty", 
    "getBaseAccountTotalMoneyValue", 
    "getBaseAccountTotalXPValue", 
    "getBaseAccountValue", 
    "getBaseAccountWotPlusBonusValue", 
    "getBaseAccountWotPlusCurrentBonusValue", 
    "getCreditsFromAdditional", 
    "getCrystalTotalValue", 
    "getCrystalValue", 
    "getDecreasingBaseAccountFactor", 
    "getDecreasingPremiumAccountFactor", 
    "getDeserterViolation", 
    "getFreeXpPiggyBank", 
    "getGoldEventValue", 
    "getGoldPiggyBank", 
    "getIncreasingBaseAccountFactor", 
    "getIncreasingPremiumAccountFactor", 
    "getIntermediateTotalGoldValue", 
    "getPremiumAccountEarnedValue", 
    "getPremiumAccountEventValue", 
    "getPremiumAccountSquadXp", 
    "getPremiumAccountSquadXpPenalty", 
    "getPremiumAccountTotalMoneyValue", 
    "getPremiumAccountTotalXPValue", 
    "getPremiumAccountValue", 
    "getPremiumAccountWotPlusBonusValue", 
    "getPremiumAccountWotPlusCurrentBonusValue", 
    "getSuicideViolation", 
    "getTotalGoldValue", 
    "getViolationsByMask", 
    "isGoldPiggyBankAvailaible", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.FairplayViolationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AFK", 
    "DESERTER", 
    "PRIORITY", 
    "SUICIDE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController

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

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors._getBaseAccountFactor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors._getPremiumAccountFactor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.presenters.packers.economics.value_extractors._getViolationPercent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleResults, penaltyType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.getAfkViolation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, __, battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.getBaseAccountEarnedValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.getBaseAccountEventValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.getBaseAccountSquadXp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.getBaseAccountSquadXpPenalty

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.getBaseAccountTotalMoneyValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.getBaseAccountTotalXPValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.getBaseAccountValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.getBaseAccountWotPlusBonusValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.getBaseAccountWotPlusCurrentBonusValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.getCreditsFromAdditional

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.value_extractors.getCrystalTotalValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.getCrystalValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.getDecreasingBaseAccountFactor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.getDecreasingPremiumAccountFactor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.presenters.packers.economics.value_extractors.getDeserterViolation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, __, battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.getFreeXpPiggyBank

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.getGoldEventValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.getGoldPiggyBank

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.getIncreasingBaseAccountFactor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.getIncreasingPremiumAccountFactor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.presenters.packers.economics.value_extractors.getIntermediateTotalGoldValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.getPremiumAccountEarnedValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.presenters.packers.economics.value_extractors.getPremiumAccountEventValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.battle_results.presenters.packers.economics.value_extractors.getPremiumAccountSquadXp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.presenters.packers.economics.value_extractors.getPremiumAccountSquadXpPenalty

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.presenters.packers.economics.value_extractors.getPremiumAccountTotalMoneyValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.presenters.packers.economics.value_extractors.getPremiumAccountTotalXPValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.presenters.packers.economics.value_extractors.getPremiumAccountValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.presenters.packers.economics.value_extractors.getPremiumAccountWotPlusBonusValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.presenters.packers.economics.value_extractors.getPremiumAccountWotPlusCurrentBonusValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.presenters.packers.economics.value_extractors.getSuicideViolation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, __, battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.getTotalGoldValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.getViolationsByMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (violationsMask)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.value_extractors.isGoldPiggyBankAvailaible

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getState (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getTier (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.FairplayViolationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.value_extractors - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.presenters.packers.economics.value_extractors - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)