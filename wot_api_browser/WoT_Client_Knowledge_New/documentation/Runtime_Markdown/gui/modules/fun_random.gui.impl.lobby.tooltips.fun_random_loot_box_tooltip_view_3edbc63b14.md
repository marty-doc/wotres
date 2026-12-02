# fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view
- **Objects:** 91
- **Updated:** 2026-12-02 10:59:48

## Objects

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/impl/lobby/tooltips/fun_random_loot_box_tooltip_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "FunAssetPacksMixin", 
    "FunRandomLootBoxTooltipView", 
    "FunRandomLootBoxTooltipViewModel", 
    "IItemsCache", 
    "ILobbyContext", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getFunRandomBonusPacker", 
    "packLootboxRewards"
  ]
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin.getModeAssetsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin.getModeAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin.getModeDetailedUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin.getModeIconsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin.getModeLocalsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin.getModeNameKwargs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin.getModeUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_FunRandomLootBoxTooltipView__itemsCache", 
    "_FunRandomLootBoxTooltipView__lobbyContext", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
  ]
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootboxTokenID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipView"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getAssetsPointer", 
    "getIconKey", 
    "getLabel", 
    "getRewards", 
    "getRewardsType", 
    "setAssetsPointer", 
    "setIconKey", 
    "setLabel", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel.getAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel.getIconKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel.setAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel.setIconKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel.setLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache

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

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.R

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

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl"
}

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl"
}

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.getFunRandomBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.packLootboxRewards

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipView.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipView._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.getCredentials (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.setCredentials (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.update (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.clear (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.ViewSettings.model (Runtime property descriptor)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache.waitForSync (Runtime property descriptor)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache.items (Runtime property descriptor)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache.update (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache.fini (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache.init (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.IItemsCache.onDisconnected (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel.getLabel (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel.setAssetsPointer (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel.setRewards (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel.getRewards (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel.setIconKey (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel.getAssetsPointer (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel.getIconKey (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel.setLabel (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.tooltips.fun_random_loot_box_tooltip_view.FunRandomLootBoxTooltipViewModel.getRewardsType (Runtime class dictionary)