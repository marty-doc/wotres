# gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view
- **Objects:** 135
- **Updated:** 2026-12-02 11:01:50

## Objects

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/rankedBattles/ranked_battles_prime_time_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "IConnectionManager", 
    "IRankedBattlesController", 
    "PREBATTLE_ACTION_NAME", 
    "R", 
    "RANKED_SUBVIEW_SOUND_SPACE", 
    "RankedBattlesPrimeTimeView", 
    "RankedPrimeTimeMeta", 
    "RankedServerPresenter", 
    "ServerListItemPresenter", 
    "absolute_import", 
    "backport", 
    "cmp", 
    "dependency"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager"
}

**Additional Topics:** Client-Server Communication

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 82, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RANKED_SUBVIEW_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_RES_ROOT", 
    "_RankedBattlesPrimeTimeView__rankedController", 
    "_getController", 
    "_getPrbActionName", 
    "_getPrbForcedActionName", 
    "_isAlertBGVisible", 
    "_populate", 
    "_serverPresenterClass"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RankedPrimeTimeMeta.RankedPrimeTimeMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView._RES_ROOT

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView._getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView._getPrbActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView._getPrbForcedActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView._isAlertBGVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView._serverPresenterClass

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedPrimeTimeMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setBackgroundSourceS", 
    "as_setHeaderDataS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedPrimeTimeMeta.as_setBackgroundSourceS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedPrimeTimeMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedPrimeTimeMeta.as_setHeaderDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedPrimeTimeMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedServerPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_RES_ROOT", 
    "_compare", 
    "_connectionMgr"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedServerPresenter._RES_ROOT

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedServerPresenter"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedServerPresenter._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedServerPresenter"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_RES_ROOT", 
    "_ServerListItemPresenter__getPrimeTimeStatus", 
    "_ServerListItemPresenter__invalidatePrimeTimeStatus", 
    "_buildTooltip", 
    "_compare", 
    "_getIsAvailable", 
    "asDict", 
    "deltaFormatter", 
    "getName", 
    "getPeripheryID", 
    "getPingStatus", 
    "getPingValue", 
    "getShortName", 
    "getTimeLeft", 
    "invalidatePingData", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "statusDeltaFormatter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter._ServerListItemPresenter__getPrimeTimeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter._ServerListItemPresenter__invalidatePrimeTimeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter._buildTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter._getIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.deltaFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.getPeripheryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.getPingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.getPingValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.getShortName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.invalidatePingData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.statusDeltaFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedServerPresenter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedServerPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedServerPresenter._RES_ROOT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedServerPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedServerPresenter._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.asDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.getPingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.getShortName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.getTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.statusDeltaFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.getPingValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.invalidatePingData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.deltaFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter._getIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter._buildTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter._ServerListItemPresenter__invalidatePrimeTimeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter._ServerListItemPresenter__getPrimeTimeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.getPeripheryID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.ServerListItemPresenter.getName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView - **INHERITS** -> gui.Scaleform.daapi.view.meta.RankedPrimeTimeMeta.RankedPrimeTimeMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView._RES_ROOT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView._getPrbForcedActionName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView._isAlertBGVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView._serverPresenterClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView._getController (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedBattlesPrimeTimeView._getPrbActionName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedPrimeTimeMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedPrimeTimeMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedPrimeTimeMeta.as_setHeaderDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedPrimeTimeMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.RankedPrimeTimeMeta.as_setBackgroundSourceS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.isConnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.areaID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.loginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.disconnect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.databaseID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_prime_time_view.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)