# gui.impl.lobby.account_dashboard.features.header_feature

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.account_dashboard.features.header_feature
- **Objects:** 150
- **Updated:** 2026-12-02 11:10:23

## Objects

### gui.impl.lobby.account_dashboard.features.header_feature

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/account_dashboard/features/header_feature.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BigWorld", 
    "ClanShortInfoTooltipContent", 
    "DialogButtons", 
    "EmblemSize", 
    "FeatureItem", 
    "HangarTooltipView", 
    "HeaderFeature", 
    "IBadgesController", 
    "IItemsCache", 
    "IPlatoonController", 
    "ISteamCompletionController", 
    "IWGNPSteamAccRequestController", 
    "IWebController", 
    "R", 
    "StatusTypes", 
    "WeakMethodProxy", 
    "_logger", 
    "backport", 
    "dependency", 
    "event_dispatcher", 
    "g_clientUpdateManager", 
    "getClanEmblemURL", 
    "getClanRoleName", 
    "logging", 
    "replaceNoneKwargsModel", 
    "showSteamAddEmailOverlay", 
    "showSteamConfirmEmailOverlay", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.ClanShortInfoTooltipContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ClanShortInfoTooltipContent__webCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "onClanEmblem32x32Received", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.ClanShortInfoTooltipContent.onClanEmblem32x32Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.ClanShortInfoTooltipContent"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.ClanShortInfoTooltipContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.ClanShortInfoTooltipContent"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Clans and Team Play

### gui.impl.lobby.account_dashboard.features.header_feature.DialogButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.EmblemSize

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "SIZE_128", 
    "SIZE_16", 
    "SIZE_256", 
    "SIZE_32", 
    "SIZE_64", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.EmblemSize._member_type_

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
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.EmblemSize"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_fillModel", 
    "createPopOverContent", 
    "createToolTipContent", 
    "fill", 
    "finalize", 
    "getViewModel", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.fill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.HangarTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.account_dashboard.features.header_feature.HangarTooltipView._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HangarTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.account_dashboard.features.header_feature.HangarTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HangarTooltipView"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_HeaderFeature__askEmailStatus", 
    "_HeaderFeature__badgesController", 
    "_HeaderFeature__createHangarTooltipView", 
    "_HeaderFeature__itemsCache", 
    "_HeaderFeature__onAccountInfoButtonClick", 
    "_HeaderFeature__onBadgesChanged", 
    "_HeaderFeature__onClanInfoChanged", 
    "_HeaderFeature__onEmailButtonClicked", 
    "_HeaderFeature__onShowBadges", 
    "_HeaderFeature__platoonCtrl", 
    "_HeaderFeature__setBadge", 
    "_HeaderFeature__steamRegistrationCtrl", 
    "_HeaderFeature__webCtrl", 
    "_HeaderFeature__wgnpSteamAccCtrl", 
    "_fillModel", 
    "_setEmailActionNeeded", 
    "_setEmailConfirmed", 
    "_updateBadges", 
    "_updateClanInfo", 
    "createToolTipContent", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__askEmailStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__createHangarTooltipView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__onAccountInfoButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__onBadgesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__onClanInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__onEmailButtonClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__onShowBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__setBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (setter, badge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._setEmailActionNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._setEmailConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._updateBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._updateClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getPrefix", 
    "getSuffix", 
    "onUpdated", 
    "select"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController.getPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController.getSuffix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController.select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badges)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache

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

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Security and Validation

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isAddEmailOverlayShown", 
    "isConfirmEmailOverlayAllowed", 
    "isLockNotificationManagerNeeded", 
    "isSteamAccount", 
    "setAddEmailOverlayShown", 
    "setConfirmEmailOverlayAllowed"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.isAddEmailOverlayShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.isConfirmEmailOverlayAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.isLockNotificationManagerNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.isSteamAccount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.setAddEmailOverlayShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.setConfirmEmailOverlayAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAllowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "addEmail", 
    "confirmEmail", 
    "emailAddedTime", 
    "getEmailStatus", 
    "statusEvents"
  ], 
  "bases": [
    "skeletons.gui.platform.wgnp_controllers.IWGNPRequestController"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController.addEmail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController.confirmEmail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController.emailAddedTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController.getEmailStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController.statusEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Security and Validation

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.impl.lobby.account_dashboard.features.header_feature.StatusTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ADDED", 
    "ADD_NEEDED", 
    "CONFIRMATION_SENT", 
    "CONFIRMED", 
    "PROCESSING", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.StatusTypes._member_type_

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
  "owner_class": "gui.impl.lobby.account_dashboard.features.header_feature.StatusTypes"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.header_feature.WeakMethodProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.impl.lobby.account_dashboard.features.header_feature.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.getClanEmblemURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clanDbID, size)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.getClanRoleName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (role)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.showSteamAddEmailOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.showSteamConfirmEmailOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.account_dashboard.features.header_feature.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.invalidate (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.addListener (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getAccountProfile (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.requestUsers (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getClanCommonData (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.stop (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getClanDbID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.isLoggedOn (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.fini (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.sendRequest (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.login (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.removeListener (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getLimits (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getClanDossier (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.resyncLogin (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getWebRequester (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.isStarted (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.start (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.init (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.changeState (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getStateID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.onStateUpdated (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.getViewModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.FeatureItem.fill (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.setAddEmailOverlayShown (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.setConfirmEmailOverlayAllowed (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.isLockNotificationManagerNeeded (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.isAddEmailOverlayShown (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.isSteamAccount (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.header_feature.ISteamCompletionController.isConfirmEmailOverlayAllowed (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.header_feature.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController.getPrefix (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController.getSuffix (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IBadgesController.select (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.account_dashboard.features.header_feature - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.header_feature - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.StatusTypes - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.StatusTypes - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.StatusTypes._member_type_ (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.header_feature.EmblemSize - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.EmblemSize - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.EmblemSize._member_type_ (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController - **INHERITS** -> skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController.statusEvents (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController.addEmail (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController.confirmEmail (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController.emailAddedTime (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IWGNPSteamAccRequestController.getEmailStatus (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature - **INHERITS** -> gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__onBadgesChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._setEmailActionNeeded (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__onShowBadges (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__onAccountInfoButtonClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__onClanInfoChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._updateBadges (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._setEmailConfirmed (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__setBadge (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._updateClanInfo (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__onEmailButtonClicked (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__createHangarTooltipView (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.HeaderFeature._HeaderFeature__askEmailStatus (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HangarTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.HangarTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.HangarTooltipView._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.HangarTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.HangarTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.header_feature.ClanShortInfoTooltipContent - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.ClanShortInfoTooltipContent - **INHERITS** -> gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.ClanShortInfoTooltipContent - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.ClanShortInfoTooltipContent.onClanEmblem32x32Received (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.ClanShortInfoTooltipContent - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.header_feature.ClanShortInfoTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.header_feature - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.impl.lobby.account_dashboard.features.header_feature.WeakMethodProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.header_feature.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.header_feature - **IMPORTS** -> BigWorld (Runtime module namespace reference)