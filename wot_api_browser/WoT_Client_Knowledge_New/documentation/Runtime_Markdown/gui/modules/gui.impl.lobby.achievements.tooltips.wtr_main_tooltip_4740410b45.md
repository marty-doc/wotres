# gui.impl.lobby.achievements.tooltips.wtr_main_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.achievements.tooltips.wtr_main_tooltip
- **Objects:** 94
- **Updated:** 2026-12-02 11:10:30

## Objects

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/achievements/tooltips/wtr_main_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "IItemsCache", 
    "ILobbyContext", 
    "R", 
    "RankModel", 
    "ViewImpl", 
    "ViewSettings", 
    "WTRMainTooltip", 
    "WTRStageChecker", 
    "WtrMainTooltipViewModel", 
    "dependency", 
    "getNormalizedValue"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getCountOfPoints", 
    "getRank", 
    "getSubRank", 
    "setCountOfPoints", 
    "setRank", 
    "setSubRank"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel.getCountOfPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel.getSubRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel.setCountOfPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel.setRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel.setSubRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WTRMainTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_WTRMainTooltip__fillRanks", 
    "_WTRMainTooltip__itemsCache", 
    "_WTRMainTooltip__lobbyContext", 
    "_WTRMainTooltip__userId", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WTRMainTooltip._WTRMainTooltip__fillRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, stages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WTRMainTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WTRMainTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WTRMainTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WTRMainTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WTRMainTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WTRStageChecker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_flatStages", 
    "_stagesRatingsCache", 
    "getStage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WTRStageChecker.getStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wtr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WTRStageChecker"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getCurrentPoints", 
    "getRank", 
    "getRanks", 
    "getRanksType", 
    "getRequiredNumberOfBattles", 
    "getSubRank", 
    "setCurrentPoints", 
    "setRank", 
    "setRanks", 
    "setRequiredNumberOfBattles", 
    "setSubRank"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel.getRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel.getRanksType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel.getRequiredNumberOfBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel.getSubRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel.setCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel.setRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel.setRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel.setRequiredNumberOfBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel.setSubRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.getNormalizedValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel.setSubRank (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel.getSubRank (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel.setRank (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel.getRank (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel.setCountOfPoints (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.RankModel.getCountOfPoints (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WTRStageChecker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WTRStageChecker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WTRStageChecker.getStage (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel.setRanks (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel.getCurrentPoints (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel.getRequiredNumberOfBattles (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel.setSubRank (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel.getSubRank (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel.setRequiredNumberOfBattles (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel.setRank (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel.getRank (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel.setCurrentPoints (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel.getRanksType (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel.getRanks (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WtrMainTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WTRMainTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WTRMainTooltip - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WTRMainTooltip._WTRMainTooltip__fillRanks (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WTRMainTooltip - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WTRMainTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WTRMainTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.WTRMainTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.wtr_main_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)