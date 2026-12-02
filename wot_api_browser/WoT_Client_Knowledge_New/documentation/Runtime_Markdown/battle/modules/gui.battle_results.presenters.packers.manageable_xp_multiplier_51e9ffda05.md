# gui.battle_results.presenters.packers.manageable_xp_multiplier

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.presenters.packers.manageable_xp_multiplier
- **Objects:** 105
- **Updated:** 2026-12-02 11:04:35

## Objects

### gui.battle_results.presenters.packers.manageable_xp_multiplier

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/presenters/packers/manageable_xp_multiplier.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "IBattleResultsPacker", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWotPlusController", 
    "ManageableXpMultiplier", 
    "PREMIUM_TYPE", 
    "PremiumXpBonusRestriction", 
    "WOT_PLUS_TIER_MAP", 
    "_RECORD", 
    "dependency", 
    "first", 
    "getAdditionalXPFactor10FromResult", 
    "getAdditionalXpBonusDiff", 
    "getAdditionalXpBonusStatus", 
    "getLeftAdditionalBonus", 
    "isAddXpBonusStatusAcceptable", 
    "isAdditionalXpBonusAvailable"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IBattleResultsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "packModel", 
    "updateModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IBattleResultsPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IBattleResultsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IBattleResultsPacker.updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IBattleResultsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache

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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController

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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ManageableXpMultiplier__itemsCache", 
    "_ManageableXpMultiplier__lobbyContext", 
    "_ManageableXpMultiplier__wotPlusController", 
    "_getXpAdditionalBonusStatus", 
    "_updateLeftCount", 
    "packModel", 
    "updateModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier._getXpAdditionalBonusStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, arenaUniqueID, reusable, hasPremiumPlus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier._updateLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, wasPremiumPlusInBattle, hasPremiumPlus, hasWotPlus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier.updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.PREMIUM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.presenters.packers.manageable_xp_multiplier.PREMIUM_TYPE.activePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, premMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.PREMIUM_TYPE"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.presenters.packers.manageable_xp_multiplier.PREMIUM_TYPE.initialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.PREMIUM_TYPE"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.presenters.packers.manageable_xp_multiplier.PremiumXpBonusRestriction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "DEPRECATEDRESULTS", 
    "FASTEREDUCATIONCREWACTIVE", 
    "FASTEREDUCATIONCREWNOTACTIVE", 
    "INVALIDBATTLETYPE", 
    "ISAPPLIED", 
    "ISNOTVICTORY", 
    "NOCREW", 
    "NORESTRICTION", 
    "NOTAPPLYINGERROR", 
    "NOVEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.presenters.packers.manageable_xp_multiplier.PremiumXpBonusRestriction._member_type_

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
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.PremiumXpBonusRestriction"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### gui.battle_results.presenters.packers.manageable_xp_multiplier._RECORD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_UNIQUE_ID", 
    "AVATARS", 
    "COMMON", 
    "COMMON_BOTS", 
    "PERSONAL", 
    "PERSONAL_AVATAR", 
    "PLAYERS", 
    "TOP_LEVEL_RECORDS", 
    "VEHICLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.getAdditionalXPFactor10FromResult

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (result, reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.getAdditionalXpBonusDiff

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.getAdditionalXpBonusStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.getLeftAdditionalBonus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.isAddXpBonusStatusAcceptable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (status, _, __)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.manageable_xp_multiplier.isAdditionalXpBonusAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.battle_results.presenters.packers.manageable_xp_multiplier.PremiumXpBonusRestriction - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.PremiumXpBonusRestriction - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.PremiumXpBonusRestriction._member_type_ (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier._RECORD - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getState (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getTier (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.items (Runtime property descriptor)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.update (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.fini (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.init (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IBattleResultsPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IBattleResultsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IBattleResultsPacker.updateModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IBattleResultsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.IBattleResultsPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier._updateLeftCount (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier.updateModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier._getXpAdditionalBonusStatus (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.update (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)