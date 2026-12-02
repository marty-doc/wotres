# gui.impl.lobby.crew.widget.crew_banner_widget

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crew.widget.crew_banner_widget
- **Objects:** 92
- **Updated:** 2026-12-02 11:11:38

## Objects

### gui.impl.lobby.crew.widget.crew_banner_widget

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/widget/crew_banner_widget.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "CrewBannerWidget", 
    "CrewBannerWidgetModel", 
    "FillAllTankmenSkillsAction", 
    "IItemsCache", 
    "ILobbyContext", 
    "R", 
    "ResetAllTankmenSkillsAction", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency", 
    "getPerksResetGracePeriod", 
    "showFillAllPerksDialog", 
    "showResetAllPerksDialog", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_CrewBannerWidget__onFill", 
    "_CrewBannerWidget__onReset", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "fillModel", 
    "itemsCache", 
    "lobbyContext", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget.LAYOUT_ID

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget"
}

**Additional Topics:** XML and Game Configuration, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget._CrewBannerWidget__onFill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget._CrewBannerWidget__onReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getIsFillDisabled", 
    "getIsResetDisabled", 
    "getSecondsLeft", 
    "onFill", 
    "onReset", 
    "setIsFillDisabled", 
    "setIsResetDisabled", 
    "setSecondsLeft"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.getIsFillDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.getIsResetDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.getSecondsLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.setIsFillDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.setIsResetDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.setSecondsLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.FillAllTankmenSkillsAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_banner_widget.FillAllTankmenSkillsAction.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.FillAllTankmenSkillsAction"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.widget.crew_banner_widget.R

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

**Additional Topics:** XML and Game Configuration, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.widget.crew_banner_widget.ResetAllTankmenSkillsAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_banner_widget.ResetAllTankmenSkillsAction.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ResetAllTankmenSkillsAction"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewFlags"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl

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

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings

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

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.getPerksResetGracePeriod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.showFillAllPerksDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.widget.crew_banner_widget.showResetAllPerksDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.widget.crew_banner_widget.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.widget.crew_banner_widget.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

## Relationships

- gui.impl.lobby.crew.widget.crew_banner_widget.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.getIsResetDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.setSecondsLeft (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.setIsFillDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.getIsFillDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.getSecondsLeft (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.setIsResetDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget.LAYOUT_ID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget.fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget._CrewBannerWidget__onFill (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget._CrewBannerWidget__onReset (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.widget.crew_banner_widget.FillAllTankmenSkillsAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_banner_widget.FillAllTankmenSkillsAction - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.FillAllTankmenSkillsAction.doAction (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ResetAllTankmenSkillsAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_banner_widget.ResetAllTankmenSkillsAction - **DECLARES_METHOD** -> gui.impl.lobby.crew.widget.crew_banner_widget.ResetAllTankmenSkillsAction.doAction (Runtime class dictionary)