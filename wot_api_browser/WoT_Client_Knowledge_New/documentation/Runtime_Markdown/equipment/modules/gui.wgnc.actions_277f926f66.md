# gui.wgnc.actions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgnc.actions
- **Objects:** 165
- **Updated:** 2026-12-02 11:18:03

## Objects

### gui.wgnc.actions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgnc/actions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "ActionsHolder", 
    "BigWorld", 
    "Callback", 
    "CustomAction", 
    "CustomActionsKeeper", 
    "HangarSoundWebApi", 
    "IBrowserController", 
    "IPromoController", 
    "IRankedBattlesController", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "OpenExternalBrowser", 
    "OpenInternalBrowser", 
    "OpenPromoBrowser", 
    "OpenRankedBrowser", 
    "OpenStrongholdBrowser", 
    "OpenWindow", 
    "PromoLogSourceType", 
    "RANKEDBATTLES_CONSTS", 
    "ReplaceButtons", 
    "ReprInjector", 
    "URLMacros", 
    "WGNC_GUI_TYPE", 
    "WebHandlersContainer", 
    "_Action", 
    "_OpenBrowser", 
    "_getActions4String", 
    "adisp_process", 
    "dependency", 
    "g_wgncEvents", 
    "showStrongholds", 
    "webApiCollection"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.actions.ActionsHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ActionsHolder__actions", 
    "clear", 
    "getAction", 
    "hasAction", 
    "hasAllActions", 
    "invoke", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.actions.ActionsHolder.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.ActionsHolder"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.ActionsHolder.getAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.ActionsHolder"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.ActionsHolder.hasAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.ActionsHolder"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.ActionsHolder.hasAllActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.ActionsHolder"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.ActionsHolder.invoke

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.ActionsHolder"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.ActionsHolder.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsHolder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.ActionsHolder"
}

**Additional Topics:** User Interface, Security and Validation

### gui.wgnc.actions.Callback

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_isInvoked", 
    "_purge", 
    "doPurge", 
    "invoke"
  ], 
  "bases": [
    "gui.wgnc.actions._Action"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.wgnc.actions.Callback.doPurge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.Callback"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.wgnc.actions.Callback.invoke

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.Callback"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.wgnc.actions.CustomAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CustomAction__getActor", 
    "invoke"
  ], 
  "bases": [
    "gui.wgnc.actions._Action"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.actions.CustomAction._CustomAction__getActor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.CustomAction"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.CustomAction.invoke

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.CustomAction"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.CustomActionsKeeper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_CustomActionsKeeper__actions", 
    "getAction", 
    "invoke", 
    "registerAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.actions.CustomActionsKeeper.getAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, actionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.CustomActionsKeeper"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.CustomActionsKeeper.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, actor, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.CustomActionsKeeper"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.CustomActionsKeeper.registerAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, actionId, actionHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.CustomActionsKeeper"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.HangarSoundWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_hangarSoundFini", 
    "getHandlers", 
    "hangarSound", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, User Interface, Hangar and Garage

### gui.wgnc.actions.HangarSoundWebApi._hangarSoundFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.HangarSoundWebApi"
}

**Additional Topics:** Sound and Audio, User Interface, Hangar and Garage

### gui.wgnc.actions.HangarSoundWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.HangarSoundWebApi"
}

**Additional Topics:** Sound and Audio, Events and Handlers, User Interface, Hangar and Garage

### gui.wgnc.actions.HangarSoundWebApi.hangarSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.HangarSoundWebApi"
}

**Additional Topics:** Sound and Audio, User Interface, Hangar and Garage

### gui.wgnc.actions.IBrowserController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addFilterHandler", 
    "delBrowser", 
    "getAllBrowsers", 
    "getBrowser", 
    "load", 
    "onBrowserAdded", 
    "onBrowserDeleted", 
    "removeFilterHandler"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.actions.IBrowserController.addFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IBrowserController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.wgnc.actions.IBrowserController.delBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IBrowserController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.actions.IBrowserController.getAllBrowsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IBrowserController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.actions.IBrowserController.getBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IBrowserController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.actions.IBrowserController.load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IBrowserController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.actions.IBrowserController.removeFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IBrowserController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.wgnc.actions.IPromoController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "getPromoCount", 
    "getUrlWithAuthParams", 
    "isActive", 
    "isPromoOpen", 
    "isTeaserOpen", 
    "onNewTeaserReceived", 
    "onPromoCountChanged", 
    "onTeaserClosed", 
    "onTeaserShown", 
    "setNewTeaserData", 
    "setUnreadPromoCount", 
    "showFieldPost", 
    "showLastTeaserPromo", 
    "showPromo", 
    "subscribePresenter", 
    "unsubscribePresenter"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.actions.IPromoController.getPromoCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.actions.IPromoController.getUrlWithAuthParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface, Security and Validation

### gui.wgnc.actions.IPromoController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.actions.IPromoController.isPromoOpen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.actions.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.actions.IPromoController.isTeaserOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.actions.IPromoController.setNewTeaserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.actions.IPromoController.setUnreadPromoCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.actions.IPromoController.showFieldPost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.actions.IPromoController.showLastTeaserPromo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.actions.IPromoController.showPromo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.actions.IPromoController.subscribePresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presentCb)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IPromoController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.wgnc.actions.IPromoController.unsubscribePresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presentCb)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IPromoController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.wgnc.actions.IRankedBattlesController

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.wgnc.actions.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.wgnc.actions.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.wgnc.actions.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.wgnc.actions.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.wgnc.actions.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.wgnc.actions.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.wgnc.actions.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.wgnc.actions.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.wgnc.actions.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.wgnc.actions.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.wgnc.actions.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.wgnc.actions.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.wgnc.actions.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.wgnc.actions.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.wgnc.actions.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.wgnc.actions.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.wgnc.actions.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.wgnc.actions.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.wgnc.actions.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.wgnc.actions.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.wgnc.actions.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.wgnc.actions.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.wgnc.actions.OpenExternalBrowser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "invoke"
  ], 
  "bases": [
    "gui.wgnc.actions._OpenBrowser"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.actions.OpenExternalBrowser.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.OpenExternalBrowser"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.OpenInternalBrowser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_browserID", 
    "_doInvoke", 
    "_getHandlers", 
    "_isSolidBorder", 
    "_showRefresh", 
    "_size", 
    "_webHandlerName", 
    "browserCtrl", 
    "invoke"
  ], 
  "bases": [
    "gui.wgnc.actions._OpenBrowser", 
    "gui.wgnc.common.WebHandlersContainer"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.actions.OpenInternalBrowser._doInvoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.OpenInternalBrowser"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.OpenInternalBrowser._getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.OpenInternalBrowser"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.actions.OpenInternalBrowser.invoke

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.OpenInternalBrowser"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.OpenPromoBrowser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_doInvoke", 
    "promoCtrl"
  ], 
  "bases": [
    "gui.wgnc.actions.OpenInternalBrowser"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.actions.OpenPromoBrowser._doInvoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.OpenPromoBrowser"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.OpenRankedBrowser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OpenRankedBrowser__rankedController", 
    "_doInvoke"
  ], 
  "bases": [
    "gui.wgnc.actions.OpenInternalBrowser"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.wgnc.actions.OpenRankedBrowser._doInvoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.OpenRankedBrowser"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.wgnc.actions.OpenStrongholdBrowser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_doInvoke"
  ], 
  "bases": [
    "gui.wgnc.actions.OpenInternalBrowser"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.actions.OpenStrongholdBrowser._doInvoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.OpenStrongholdBrowser"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.actions.OpenWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_target", 
    "getTarget", 
    "invoke", 
    "validate"
  ], 
  "bases": [
    "gui.wgnc.actions._Action"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.actions.OpenWindow.getTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.OpenWindow"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.OpenWindow.invoke

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.OpenWindow"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.OpenWindow.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsHolder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.OpenWindow"
}

**Additional Topics:** User Interface, Security and Validation

### gui.wgnc.actions.PromoLogSourceType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTER_BATTLE", 
    "FIRST_LOGIN", 
    "PRMP", 
    "SSE", 
    "WGNC"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.actions.RANKEDBATTLES_CONSTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "INTRO_STATE_BEFORE_SEASON", 
    "INTRO_STATE_DISABLED", 
    "INTRO_STATE_NORMAL", 
    "RANKED_BATTLES_INFO_ID", 
    "RANKED_BATTLES_RANKS_ID", 
    "RANKED_BATTLES_RATING_ID", 
    "RANKED_BATTLES_REWARDS_ID", 
    "RANKED_BATTLES_REWARDS_LEAGUES_ID", 
    "RANKED_BATTLES_REWARDS_RANKEDS_ID", 
    "RANKED_BATTLES_REWARDS_YEAR_ID", 
    "RANKED_BATTLES_SHOP_ID", 
    "RANKED_BATTLES_YEAR_RATING_ID", 
    "RANKED_REWARDS_RANK_CURRENT", 
    "RANKED_REWARDS_RANK_LOCKED", 
    "RANKED_REWARDS_RANK_NEXT", 
    "RANKED_REWARDS_RANK_RECEIVED", 
    "RANKED_REWARDS_REWARDS_COUNT_4", 
    "RANKED_REWARDS_REWARDS_COUNT_5", 
    "RANKED_REWARDS_REWARDS_COUNT_7", 
    "RANKED_REWARDS_REWARD_SIZE_BIG", 
    "RANKED_REWARDS_REWARD_SIZE_SMALL", 
    "RANKED_REWARDS_YEAR_BIG", 
    "RANKED_REWARDS_YEAR_LARGE", 
    "RANKED_REWARDS_YEAR_MAIN_AVAILABLE_FOR", 
    "RANKED_REWARDS_YEAR_MEDIUM", 
    "RANKED_REWARDS_YEAR_SMALL", 
    "STATUS_ID_CURRENT", 
    "STATUS_ID_DONE", 
    "STATUS_ID_LOCK", 
    "WIDGET_MEDIUM_WIDTH", 
    "WIDGET_SMALL_WIDTH", 
    "YEAR_REWARD_SELECTED_STATUSES", 
    "YEAR_REWARD_STATUS_CURRENT", 
    "YEAR_REWARD_STATUS_CURRENT_CHOOSE", 
    "YEAR_REWARD_STATUS_CURRENT_FINAL", 
    "YEAR_REWARD_STATUS_LOCKED", 
    "YEAR_REWARD_STATUS_LOCKED_FINAL", 
    "YEAR_REWARD_STATUS_PASSED", 
    "YEAR_REWARD_STATUS_PASSED_FINAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### gui.wgnc.actions.ReplaceButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_text", 
    "getTextToReplace", 
    "invoke"
  ], 
  "bases": [
    "gui.wgnc.actions._Action"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.actions.ReplaceButtons.getTextToReplace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.ReplaceButtons"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgnc.actions.ReplaceButtons.invoke

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.ReplaceButtons"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.actions.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.ReprInjector"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.ReprInjector"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.URLMacros

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.actions.URLMacros._getUserMacrosName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, macros)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.URLMacros"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.URLMacros._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.URLMacros"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.URLMacros.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.URLMacros"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.URLMacros.hasMarcos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.URLMacros"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.URLMacros.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.URLMacros"
}

**Additional Topics:** User Interface

### gui.wgnc.actions.WGNC_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BASIC_WINDOW", 
    "BROWSER", 
    "COMPLEX_WINDOW", 
    "POP_UP", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.actions.WebHandlersContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_webHandlers", 
    "addWebHandler", 
    "getWebHandler", 
    "removeWebHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.actions.WebHandlersContainer.addWebHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.WebHandlersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.actions.WebHandlersContainer.getWebHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.WebHandlersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.actions.WebHandlersContainer.removeWebHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions.WebHandlersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.actions._Action

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_name", 
    "getName", 
    "invoke", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.actions._Action.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions._Action"
}

**Additional Topics:** User Interface

### gui.wgnc.actions._Action.invoke

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions._Action"
}

**Additional Topics:** User Interface

### gui.wgnc.actions._Action.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsHolder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions._Action"
}

**Additional Topics:** User Interface, Security and Validation

### gui.wgnc.actions._OpenBrowser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_url", 
    "getURL"
  ], 
  "bases": [
    "gui.wgnc.actions._Action"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.actions._OpenBrowser.getURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.actions._OpenBrowser"
}

**Additional Topics:** User Interface

### gui.wgnc.actions._getActions4String

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.wgnc.actions.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.wgnc.actions.showStrongholds

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url=, reloadView=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.actions.webApiCollection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*apiProviders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.wgnc.actions.OpenExternalBrowser - **INHERITS** -> gui.wgnc.actions._OpenBrowser (Runtime class __bases__)
- gui.wgnc.actions.OpenExternalBrowser - **DECLARES_METHOD** -> gui.wgnc.actions.OpenExternalBrowser.invoke (Runtime class dictionary)
- gui.wgnc.actions.URLMacros - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.actions.URLMacros - **DECLARES_METHOD** -> gui.wgnc.actions.URLMacros.parse (Runtime class dictionary)
- gui.wgnc.actions.URLMacros - **DECLARES_METHOD** -> gui.wgnc.actions.URLMacros.clear (Runtime class dictionary)
- gui.wgnc.actions.URLMacros - **DECLARES_METHOD** -> gui.wgnc.actions.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.wgnc.actions.URLMacros - **DECLARES_METHOD** -> gui.wgnc.actions.URLMacros.hasMarcos (Runtime class dictionary)
- gui.wgnc.actions.URLMacros - **DECLARES_METHOD** -> gui.wgnc.actions.URLMacros._replace (Runtime class dictionary)
- gui.wgnc.actions.CustomActionsKeeper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.actions.CustomActionsKeeper - **DECLARES_METHOD** -> gui.wgnc.actions.CustomActionsKeeper.getAction (Runtime class dictionary)
- gui.wgnc.actions.CustomActionsKeeper - **DECLARES_METHOD** -> gui.wgnc.actions.CustomActionsKeeper.invoke (Runtime class dictionary)
- gui.wgnc.actions.CustomActionsKeeper - **DECLARES_METHOD** -> gui.wgnc.actions.CustomActionsKeeper.registerAction (Runtime class dictionary)
- gui.wgnc.actions.PromoLogSourceType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgnc.actions.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.actions.ReprInjector - **DECLARES_METHOD** -> gui.wgnc.actions.ReprInjector.simple (Runtime class dictionary)
- gui.wgnc.actions.ReprInjector - **DECLARES_METHOD** -> gui.wgnc.actions.ReprInjector.withParent (Runtime class dictionary)
- gui.wgnc.actions.OpenRankedBrowser - **INHERITS** -> gui.wgnc.actions.OpenInternalBrowser (Runtime class __bases__)
- gui.wgnc.actions.OpenRankedBrowser - **DECLARES_METHOD** -> gui.wgnc.actions.OpenRankedBrowser._doInvoke (Runtime class dictionary)
- gui.wgnc.actions.HangarSoundWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.actions.HangarSoundWebApi - **DECLARES_METHOD** -> gui.wgnc.actions.HangarSoundWebApi.getHandlers (Runtime class dictionary)
- gui.wgnc.actions.HangarSoundWebApi - **DECLARES_METHOD** -> gui.wgnc.actions.HangarSoundWebApi._hangarSoundFini (Runtime class dictionary)
- gui.wgnc.actions.HangarSoundWebApi - **DECLARES_METHOD** -> gui.wgnc.actions.HangarSoundWebApi.hangarSound (Runtime class dictionary)
- gui.wgnc.actions.Callback - **INHERITS** -> gui.wgnc.actions._Action (Runtime class __bases__)
- gui.wgnc.actions.Callback - **DECLARES_METHOD** -> gui.wgnc.actions.Callback.invoke (Runtime class dictionary)
- gui.wgnc.actions.Callback - **DECLARES_METHOD** -> gui.wgnc.actions.Callback.doPurge (Runtime class dictionary)
- gui.wgnc.actions.ReplaceButtons - **INHERITS** -> gui.wgnc.actions._Action (Runtime class __bases__)
- gui.wgnc.actions.ReplaceButtons - **DECLARES_METHOD** -> gui.wgnc.actions.ReplaceButtons.invoke (Runtime class dictionary)
- gui.wgnc.actions.ReplaceButtons - **DECLARES_METHOD** -> gui.wgnc.actions.ReplaceButtons.getTextToReplace (Runtime class dictionary)
- gui.wgnc.actions.IBrowserController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.wgnc.actions.IBrowserController - **DECLARES_METHOD** -> gui.wgnc.actions.IBrowserController.load (Runtime class dictionary)
- gui.wgnc.actions.IBrowserController - **DECLARES_METHOD** -> gui.wgnc.actions.IBrowserController.getAllBrowsers (Runtime class dictionary)
- gui.wgnc.actions.IBrowserController - **DECLARES_METHOD** -> gui.wgnc.actions.IBrowserController.removeFilterHandler (Runtime class dictionary)
- gui.wgnc.actions.IBrowserController - **DECLARES_METHOD** -> gui.wgnc.actions.IBrowserController.addFilterHandler (Runtime class dictionary)
- gui.wgnc.actions.IBrowserController - **DECLARES_METHOD** -> gui.wgnc.actions.IBrowserController.getBrowser (Runtime class dictionary)
- gui.wgnc.actions.IBrowserController - **DECLARES_METHOD** -> gui.wgnc.actions.IBrowserController.delBrowser (Runtime class dictionary)
- gui.wgnc.actions.OpenWindow - **INHERITS** -> gui.wgnc.actions._Action (Runtime class __bases__)
- gui.wgnc.actions.OpenWindow - **DECLARES_METHOD** -> gui.wgnc.actions.OpenWindow.getTarget (Runtime class dictionary)
- gui.wgnc.actions.OpenWindow - **DECLARES_METHOD** -> gui.wgnc.actions.OpenWindow.invoke (Runtime class dictionary)
- gui.wgnc.actions.OpenWindow - **DECLARES_METHOD** -> gui.wgnc.actions.OpenWindow.validate (Runtime class dictionary)
- gui.wgnc.actions.CustomAction - **INHERITS** -> gui.wgnc.actions._Action (Runtime class __bases__)
- gui.wgnc.actions.CustomAction - **DECLARES_METHOD** -> gui.wgnc.actions.CustomAction.invoke (Runtime class dictionary)
- gui.wgnc.actions.CustomAction - **DECLARES_METHOD** -> gui.wgnc.actions.CustomAction._CustomAction__getActor (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.wgnc.actions.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController - **DECLARES_METHOD** -> gui.wgnc.actions.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.wgnc.actions.IPromoController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.wgnc.actions.IPromoController - **DECLARES_METHOD** -> gui.wgnc.actions.IPromoController.setUnreadPromoCount (Runtime class dictionary)
- gui.wgnc.actions.IPromoController - **DECLARES_METHOD** -> gui.wgnc.actions.IPromoController.showPromo (Runtime class dictionary)
- gui.wgnc.actions.IPromoController - **DECLARES_METHOD** -> gui.wgnc.actions.IPromoController.setNewTeaserData (Runtime class dictionary)
- gui.wgnc.actions.IPromoController - **DECLARES_PROPERTY** -> gui.wgnc.actions.IPromoController.isPromoOpen (Runtime property descriptor)
- gui.wgnc.actions.IPromoController - **DECLARES_METHOD** -> gui.wgnc.actions.IPromoController.showLastTeaserPromo (Runtime class dictionary)
- gui.wgnc.actions.IPromoController - **DECLARES_METHOD** -> gui.wgnc.actions.IPromoController.subscribePresenter (Runtime class dictionary)
- gui.wgnc.actions.IPromoController - **DECLARES_METHOD** -> gui.wgnc.actions.IPromoController.isTeaserOpen (Runtime class dictionary)
- gui.wgnc.actions.IPromoController - **DECLARES_METHOD** -> gui.wgnc.actions.IPromoController.unsubscribePresenter (Runtime class dictionary)
- gui.wgnc.actions.IPromoController - **DECLARES_METHOD** -> gui.wgnc.actions.IPromoController.getUrlWithAuthParams (Runtime class dictionary)
- gui.wgnc.actions.IPromoController - **DECLARES_METHOD** -> gui.wgnc.actions.IPromoController.isActive (Runtime class dictionary)
- gui.wgnc.actions.IPromoController - **DECLARES_METHOD** -> gui.wgnc.actions.IPromoController.getPromoCount (Runtime class dictionary)
- gui.wgnc.actions.IPromoController - **DECLARES_METHOD** -> gui.wgnc.actions.IPromoController.showFieldPost (Runtime class dictionary)
- gui.wgnc.actions.OpenPromoBrowser - **INHERITS** -> gui.wgnc.actions.OpenInternalBrowser (Runtime class __bases__)
- gui.wgnc.actions.OpenPromoBrowser - **DECLARES_METHOD** -> gui.wgnc.actions.OpenPromoBrowser._doInvoke (Runtime class dictionary)
- gui.wgnc.actions.ActionsHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.actions.ActionsHolder - **DECLARES_METHOD** -> gui.wgnc.actions.ActionsHolder.getAction (Runtime class dictionary)
- gui.wgnc.actions.ActionsHolder - **DECLARES_METHOD** -> gui.wgnc.actions.ActionsHolder.invoke (Runtime class dictionary)
- gui.wgnc.actions.ActionsHolder - **DECLARES_METHOD** -> gui.wgnc.actions.ActionsHolder.hasAllActions (Runtime class dictionary)
- gui.wgnc.actions.ActionsHolder - **DECLARES_METHOD** -> gui.wgnc.actions.ActionsHolder.clear (Runtime class dictionary)
- gui.wgnc.actions.ActionsHolder - **DECLARES_METHOD** -> gui.wgnc.actions.ActionsHolder.hasAction (Runtime class dictionary)
- gui.wgnc.actions.ActionsHolder - **DECLARES_METHOD** -> gui.wgnc.actions.ActionsHolder.validate (Runtime class dictionary)
- gui.wgnc.actions.WebHandlersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.actions.WebHandlersContainer - **DECLARES_METHOD** -> gui.wgnc.actions.WebHandlersContainer.addWebHandler (Runtime class dictionary)
- gui.wgnc.actions.WebHandlersContainer - **DECLARES_METHOD** -> gui.wgnc.actions.WebHandlersContainer.removeWebHandler (Runtime class dictionary)
- gui.wgnc.actions.WebHandlersContainer - **DECLARES_METHOD** -> gui.wgnc.actions.WebHandlersContainer.getWebHandler (Runtime class dictionary)
- gui.wgnc.actions.RANKEDBATTLES_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.actions - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.wgnc.actions.OpenInternalBrowser - **INHERITS** -> gui.wgnc.actions._OpenBrowser (Runtime class __bases__)
- gui.wgnc.actions.OpenInternalBrowser - **INHERITS** -> gui.wgnc.common.WebHandlersContainer (Runtime class __bases__)
- gui.wgnc.actions.OpenInternalBrowser - **DECLARES_METHOD** -> gui.wgnc.actions.OpenInternalBrowser.invoke (Runtime class dictionary)
- gui.wgnc.actions.OpenInternalBrowser - **DECLARES_METHOD** -> gui.wgnc.actions.OpenInternalBrowser._getHandlers (Runtime class dictionary)
- gui.wgnc.actions.OpenInternalBrowser - **DECLARES_METHOD** -> gui.wgnc.actions.OpenInternalBrowser._doInvoke (Runtime class dictionary)
- gui.wgnc.actions._OpenBrowser - **INHERITS** -> gui.wgnc.actions._Action (Runtime class __bases__)
- gui.wgnc.actions._OpenBrowser - **DECLARES_METHOD** -> gui.wgnc.actions._OpenBrowser.getURL (Runtime class dictionary)
- gui.wgnc.actions.OpenStrongholdBrowser - **INHERITS** -> gui.wgnc.actions.OpenInternalBrowser (Runtime class __bases__)
- gui.wgnc.actions.OpenStrongholdBrowser - **DECLARES_METHOD** -> gui.wgnc.actions.OpenStrongholdBrowser._doInvoke (Runtime class dictionary)
- gui.wgnc.actions._Action - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.actions._Action - **DECLARES_METHOD** -> gui.wgnc.actions._Action.invoke (Runtime class dictionary)
- gui.wgnc.actions._Action - **DECLARES_METHOD** -> gui.wgnc.actions._Action.getName (Runtime class dictionary)
- gui.wgnc.actions._Action - **DECLARES_METHOD** -> gui.wgnc.actions._Action.validate (Runtime class dictionary)
- gui.wgnc.actions - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.wgnc.actions.WGNC_GUI_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)