# gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter
- **Objects:** 136
- **Updated:** 2026-12-02 11:12:12

## Objects

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "EntryPointTooltip", 
    "EntryPointViewModel", 
    "IItemsCache", 
    "ILobbyContext", 
    "ILootBoxSystemController", 
    "IS_LOOT_BOXES_ENABLED", 
    "LOOTBOX_SYSTEM_CONFIG", 
    "LOOT_BOXES_HAS_NEW", 
    "LootboxEntryPointPresenter", 
    "R", 
    "ViewComponent", 
    "ViewID", 
    "Views", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getServerUTCTime", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_EntryPointTooltip__eventName", 
    "_EntryPointTooltip__getEventExpireTime", 
    "_EntryPointTooltip__lootBoxes", 
    "_EntryPointTooltip__onLootBoxesStatusChanged", 
    "_EntryPointTooltip__updateState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip._EntryPointTooltip__getEventExpireTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip._EntryPointTooltip__onLootBoxesStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip._EntryPointTooltip__updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getBoxesCount", 
    "getEventExpireTime", 
    "getEventName", 
    "getHasNew", 
    "getIsEnabled", 
    "onEntryClick", 
    "setBoxesCount", 
    "setEventExpireTime", 
    "setEventName", 
    "setHasNew", 
    "setIsEnabled"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel.getBoxesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel.getEventExpireTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel.getEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel.getHasNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel.getIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel.setBoxesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel.setEventExpireTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel.setEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel.setHasNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel.setIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.eventNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getActiveBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getActiveEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getActiveTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getBoxInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getBoxInfoByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getBoxesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getBoxesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getBoxesPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getPendingRerollRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.isEnoughMoneyForReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.isLootBoxesAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.mainEntryPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.resetStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.useStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IS_LOOT_BOXES_ENABLED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isLootBoxesEnabled

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LOOTBOX_SYSTEM_CONFIG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootbox_system_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LOOT_BOXES_HAS_NEW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBoxesHasNew

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_LootboxEntryPointPresenter__fillEventInfo", 
    "_LootboxEntryPointPresenter__getEnabled", 
    "_LootboxEntryPointPresenter__getEventExpireTime", 
    "_LootboxEntryPointPresenter__itemsCache", 
    "_LootboxEntryPointPresenter__lobbyContext", 
    "_LootboxEntryPointPresenter__lootBoxes", 
    "_LootboxEntryPointPresenter__onAvailabilityChanged", 
    "_LootboxEntryPointPresenter__onBoxesCountChanged", 
    "_LootboxEntryPointPresenter__onLootBoxesStatusChanged", 
    "_LootboxEntryPointPresenter__onServerSettingsChanged", 
    "_LootboxEntryPointPresenter__showMain", 
    "_LootboxEntryPointPresenter__updateBoxesCount", 
    "_LootboxEntryPointPresenter__updateTime", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._LootboxEntryPointPresenter__fillEventInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEventExpireTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onAvailabilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onBoxesCountChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onLootBoxesStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._LootboxEntryPointPresenter__showMain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AUTOOPEN", 
    "INFO", 
    "INTRO", 
    "MAIN", 
    "SHOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewID._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewID"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.Views

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_ViewsResolver__loaders", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.lootbox_system.base.common._ViewsResolver"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter._logger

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

## Relationships

- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel.setEventExpireTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel.setBoxesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel.getHasNew (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel.getIsEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel.getEventExpireTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel.setIsEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel.setEventName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel.getEventName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel.setHasNew (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointViewModel.getBoxesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter - **EXPOSES_RUNTIME_INSTANCE** -> gui.lootbox_system.base.common._ViewsResolver (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._LootboxEntryPointPresenter__showMain (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._LootboxEntryPointPresenter__fillEventInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onAvailabilityChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEventExpireTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateBoxesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onLootBoxesStatusChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onBoxesCountChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewID - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewID - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewID - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewID._member_type_ (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip._EntryPointTooltip__updateState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip._EntryPointTooltip__onLootBoxesStatusChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip._EntryPointTooltip__getEventExpireTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.lootbox_entry_point_presenter.EntryPointTooltip._getEvents (Runtime class dictionary)