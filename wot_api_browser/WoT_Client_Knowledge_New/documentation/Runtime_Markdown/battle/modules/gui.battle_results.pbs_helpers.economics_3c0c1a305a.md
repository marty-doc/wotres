# gui.battle_results.pbs_helpers.economics

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.pbs_helpers.economics
- **Objects:** 82
- **Updated:** 2026-12-02 11:04:32

## Objects

### gui.battle_results.pbs_helpers.economics

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/pbs_helpers/economics.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "FinancialRecordValues", 
    "IWotPlusController", 
    "_CAPS", 
    "dependency", 
    "first", 
    "getCreditsToShow", 
    "getDirectFreeXpRecords", 
    "getDirectMoneyRecords", 
    "getDirectXpRecords", 
    "getTotalCreditsToShow", 
    "getTotalCrystalsToShow", 
    "getTotalFreeXPToShow", 
    "getTotalXPToShow", 
    "hasAogasFine", 
    "hasCreditsPetFactor", 
    "hasCreditsReferralFactor", 
    "hasHighScope", 
    "hasXpPetFactor", 
    "hasXpReferralFactor", 
    "isCreditsAvailable", 
    "isFreeXpAvailable", 
    "isGoldPiggyBankAvailaible", 
    "isPiggyBankCreditsAvailable", 
    "isPiggyBankFreeXpAvailable", 
    "isPiggyBankGoldAvailable", 
    "isWotPlusBonusEnabled", 
    "isXpAvailable", 
    "namedtuple", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.FinancialRecordValues

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

FinancialRecordValues(baseAccountValue, premiumAccountValue, additionalValue, extraValue, baseAccountValueWithWotPlus, premiumAccountValueWithWotPlus)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "additionalValue", 
    "baseAccountValue", 
    "baseAccountValueWithWotPlus", 
    "extraValue", 
    "premiumAccountValue", 
    "premiumAccountValueWithWotPlus"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.pbs_helpers.economics.FinancialRecordValues._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.FinancialRecordValues"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.FinancialRecordValues._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new FinancialRecordValues object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.FinancialRecordValues"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.FinancialRecordValues._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new FinancialRecordValues object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.FinancialRecordValues"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.FinancialRecordValues.additionalValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.pbs_helpers.economics.FinancialRecordValues"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.FinancialRecordValues.baseAccountValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.pbs_helpers.economics.FinancialRecordValues"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.FinancialRecordValues.baseAccountValueWithWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.pbs_helpers.economics.FinancialRecordValues"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.FinancialRecordValues.extraValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.pbs_helpers.economics.FinancialRecordValues"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.FinancialRecordValues.premiumAccountValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.pbs_helpers.economics.FinancialRecordValues"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.pbs_helpers.economics.FinancialRecordValues.premiumAccountValueWithWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.pbs_helpers.economics.FinancialRecordValues"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.pbs_helpers.economics.IWotPlusController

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

### gui.battle_results.pbs_helpers.economics.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.pbs_helpers.economics.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_results.pbs_helpers.economics.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.pbs_helpers.economics.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.pbs_helpers.economics.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.pbs_helpers.economics.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.pbs_helpers.economics.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_results.pbs_helpers.economics.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_results.pbs_helpers.economics.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics._CAPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 195, 
  "attribute_names": [
    "ACHIEVEMENT_CONDITIONS_EXT", 
    "ADDITIONAL_XP_POSTBATTLE", 
    "AFL_ENABLED", 
    "AI_ONLY_VICTORY", 
    "ALLY_STUN_PENALTY", 
    "ALLY_STUN_TEAM_KILL", 
    "ALLY_TEAM_KILL", 
    "ALL_TRACERS_VISIBLE", 
    "ANONYMIZER", 
    "ANONYMIZER_ENEMY_TEAM", 
    "ARENA_COMMANDS", 
    "ARENA_INFO", 
    "AUTOSHOOT_RELAXATION", 
    "AVATAR_QUESTS", 
    "BALANCE_BATTLE_MODIFIERS", 
    "BATTLEROYALE", 
    "BATTLE_NOTIFIER", 
    "BECOME_AN_OBSERVER_AFTER_DEATH", 
    "BOOSTERS", 
    "CLAN_BOOSTERS", 
    "COMMENDATIONS_LIVE_TAGS", 
    "COMMENDATIONS_MESSAGES", 
    "COMMON_CHAT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CONE_VISIBILITY", 
    "CREDITS", 
    "CREW_IMMUNE_TO_DAMAGE", 
    "CREW_XP", 
    "CUSTOMIZATION_PROGRESSION", 
    "CUSTOM_ALLY_DAMAGE_EFFECT", 
    "CYBERSPORT_RATING", 
    "DAILY_MULTIPLIED_XP", 
    "DAILY_QUESTS", 
    "DAMAGE_VEHICLE", 
    "DEATHZONES", 
    "DEATH_ZONES", 
    "DESTRUCTIBLE_ENTITIES", 
    "DETAILED_XP", 
    "DISABLE_ARENA_REUSE", 
    "DISABLE_ARTY_AIMING_MODE", 
    "DISABLE_AUTO_AIM", 
    "DISABLE_DEFAULT_SIXTH_SENSE", 
    "DISABLE_SNIPER_AIMING_MODE", 
    "DISABLE_TURRET_DETACH", 
    "DISABLE_VISUAL_SCRIPT", 
    "DOG_TAG", 
    "DONT_SHOW_BATTLE_RESULTS_IMMEDIATELY", 
    "DOSSIER_15X15", 
    "DOSSIER_30X30", 
    "DOSSIER_7X7", 
    "DOSSIER_ACHIEVEMENTS", 
    "DOSSIER_ACHIEVEMENTS_15X15", 
    "DOSSIER_ACHIEVEMENTS_7X7", 
    "DOSSIER_ACHIEVEMENTS_EPIC_BATTLE", 
    "DOSSIER_ACHIEVEMENTS_FALLOUT", 
    "DOSSIER_ACHIEVEMENTS_RANKED15X15", 
    "DOSSIER_ACHIEVEMENTS_RATED7X7", 
    "DOSSIER_ACHIEVEMENTS_SORTIE", 
    "DOSSIER_CLAN", 
    "DOSSIER_EPIC_BATTLE", 
    "DOSSIER_FALLOUT", 
    "DOSSIER_FORT_BATTLE", 
    "DOSSIER_GLOBAL_MAP", 
    "DOSSIER_KILL_LIST", 
    "DOSSIER_MARKS_ON_GUN", 
    "DOSSIER_MARK_OF_MASTERY", 
    "DOSSIER_MAX15X15", 
    "DOSSIER_MAX30X30", 
    "DOSSIER_MAX7X7", 
    "DOSSIER_MAXFALLOUT", 
    "DOSSIER_MAXFORTBATTLE", 
    "DOSSIER_MAXRANKED", 
    "DOSSIER_MAXRATED7X7", 
    "DOSSIER_MAXSORTIE", 
    "DOSSIER_MAX_EPIC_BATTLE", 
    "DOSSIER_RANKED", 
    "DOSSIER_RATED7X7", 
    "DOSSIER_SORTIE", 
    "DOSSIER_TOTAL", 
    "DYN_SQUADS", 
    "EPIC", 
    "EVENT_BOOSTERS", 
    "EXTENDED_SPG_MECHANICS", 
    "EXTERNAL_WINNER_PROCESSOR", 
    "FAIRPLAY", 
    "FLAG_MECHANICS", 
    "FOLLOW_WINNER", 
    "FORCE_AI", 
    "FORCE_DROWN", 
    "FORT_BATTLE", 
    "FREE_AMMO", 
    "FREE_BATTLE_RESOURCES", 
    "FREE_XP", 
    "GRINCH", 
    "HEALTH_BROADCAST", 
    "HIGHLIGHT_BOTS_AS_PLAYERS_IN_BC", 
    "HOLIDAY_OPS_BONUSES", 
    "INFINITE_AMMO", 
    "INTERACTIVE_STATS", 
    "IN_BATTLE_UPGRADES", 
    "IN_BATTLE_XP", 
    "LASER_SIGHT", 
    "LAST_STAND", 
    "LIFT_OVER", 
    "LOG_ALL_VEHICLES", 
    "LOOT", 
    "LOOT_DROP", 
    "MAPBOX", 
    "MATCHMAKER_STATS", 
    "META", 
    "MULTITEAMS", 
    "NOVICE_STATS", 
    "NO_ALLY_DAMAGE", 
    "NO_ART_PREPARATION", 
    "NO_EMPTY_VITAL_HISTORY", 
    "NO_PREBATTLE_MARKERS", 
    "NO_PREFAB_EFFECTS", 
    "NO_RECONNECT", 
    "NO_REMOVE_RENTED_STYLE", 
    "OBSERVER_INFO", 
    "OBSERVER_SEES_ALL", 
    "OVERRIDE_BONUS_CAPS", 
    "OVERTIME_MECHANIC", 
    "PET_SYSTEM_BONUSES", 
    "PIGGY_BANK_CREDITS", 
    "PIGGY_BANK_FREE_XP", 
    "PLAYER_RANK_MECHANICS", 
    "PLAYER_SATISFACTION_RATING", 
    "POINTS_OF_INTEREST", 
    "PREM_CREDITS", 
    "PREM_DYN_CURRENCIES", 
    "PREM_QUESTS", 
    "PREM_SQUAD_CREDITS", 
    "PREM_TMEN_XP", 
    "PREM_VEHICLE", 
    "PREM_XP", 
    "PRESTIGE_SYSTEM", 
    "PRESTIGE_SYSTEM_HUD", 
    "PRE_BATTLE_HIGHLIGHTS", 
    "PROTECTION_ZONE", 
    "QUESTS", 
    "RADAR", 
    "RAGE_MECHANICS", 
    "RANKED", 
    "RANSOM_IN", 
    "RANSOM_OUT", 
    "RECOVERY_MECHANIC", 
    "REFSYSTEM_20_BONUS", 
    "REF_SYSTEM_BONUS", 
    "RENT_BATTLES_COUNTED", 
    "REPAIR_MECHANICS", 
    "RESOURCE_POINTS", 
    "RESPAWN", 
    "RESULTS", 
    "REWARD_FOR_ACHIEVEMENT", 
    "RIGGED_BATTLE_PENALTY", 
    "ROLE_SYSTEM", 
    "RTS_COMPONENT", 
    "SAFE_TO_LEAVE", 
    "SECTOR_MECHANICS", 
    "SERVER_REPLAY", 
    "SPAM_PROTECTION", 
    "SPAWN_KEY_POINTS", 
    "SQUADS", 
    "SQUAD_MULTITEAMS", 
    "SQUAD_XP", 
    "STAT_TRACKERS_STATS", 
    "STEP_REPAIR_MECHANIC", 
    "SUPPORT_AI", 
    "SWITCH_SETUPS", 
    "TEAM_HEALTH_BAR", 
    "TKILL_RATING", 
    "TRIGGERS", 
    "VEHICLES_AREA_MARKER", 
    "VEHICLES_SPAWN_LIST_STORAGE", 
    "VEHICLE_IN_BATTLE_SELECTION", 
    "VEHICLE_NO_DAMAGE_FROM_STATICS", 
    "VEHICLE_REMOVAL", 
    "VICTORY_DEFEAT_MESSAGE", 
    "VISION_OVERRIDE", 
    "VPP_MODIFICATIONS", 
    "W2GT", 
    "WIN_POINTS_MECHANICS", 
    "WOT_PLUS_PRO_BOOST", 
    "XP", 
    "_ARENA_BONUS_TYPE_CAPS__RULES", 
    "_typeToCaps", 
    "check", 
    "checkAll", 
    "checkAny", 
    "get", 
    "init"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics._CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics._CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics._CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics._CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics._CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.pbs_helpers.economics._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.getCreditsToShow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.economics.getDirectFreeXpRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.getDirectMoneyRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.getDirectXpRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.getTotalCreditsToShow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.economics.getTotalCrystalsToShow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.getTotalFreeXPToShow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.getTotalXPToShow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.hasAogasFine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.hasCreditsPetFactor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.economics.hasCreditsReferralFactor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.economics.hasHighScope

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.hasXpPetFactor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.hasXpReferralFactor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.isCreditsAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.economics.isFreeXpAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.isGoldPiggyBankAvailaible

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.isPiggyBankCreditsAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.pbs_helpers.economics.isPiggyBankFreeXpAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.isPiggyBankGoldAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.isWotPlusBonusEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.isXpAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.economics.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.battle_results.pbs_helpers.economics.FinancialRecordValues - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.pbs_helpers.economics.FinancialRecordValues - **DECLARES_PROPERTY** -> gui.battle_results.pbs_helpers.economics.FinancialRecordValues.premiumAccountValue (Runtime property descriptor)
- gui.battle_results.pbs_helpers.economics.FinancialRecordValues - **DECLARES_PROPERTY** -> gui.battle_results.pbs_helpers.economics.FinancialRecordValues.baseAccountValueWithWotPlus (Runtime property descriptor)
- gui.battle_results.pbs_helpers.economics.FinancialRecordValues - **DECLARES_PROPERTY** -> gui.battle_results.pbs_helpers.economics.FinancialRecordValues.baseAccountValue (Runtime property descriptor)
- gui.battle_results.pbs_helpers.economics.FinancialRecordValues - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.FinancialRecordValues._make (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.FinancialRecordValues - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.FinancialRecordValues._replace (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.FinancialRecordValues - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.FinancialRecordValues._asdict (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.FinancialRecordValues - **DECLARES_PROPERTY** -> gui.battle_results.pbs_helpers.economics.FinancialRecordValues.extraValue (Runtime property descriptor)
- gui.battle_results.pbs_helpers.economics.FinancialRecordValues - **DECLARES_PROPERTY** -> gui.battle_results.pbs_helpers.economics.FinancialRecordValues.additionalValue (Runtime property descriptor)
- gui.battle_results.pbs_helpers.economics.FinancialRecordValues - **DECLARES_PROPERTY** -> gui.battle_results.pbs_helpers.economics.FinancialRecordValues.premiumAccountValueWithWotPlus (Runtime property descriptor)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.getState (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.getTier (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_results.pbs_helpers.economics - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.pbs_helpers.economics._CAPS - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics._CAPS.init (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics._CAPS - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics._CAPS.checkAny (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics._CAPS - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics._CAPS.get (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics._CAPS - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics._CAPS.check (Runtime class dictionary)
- gui.battle_results.pbs_helpers.economics._CAPS - **DECLARES_METHOD** -> gui.battle_results.pbs_helpers.economics._CAPS.checkAll (Runtime class dictionary)