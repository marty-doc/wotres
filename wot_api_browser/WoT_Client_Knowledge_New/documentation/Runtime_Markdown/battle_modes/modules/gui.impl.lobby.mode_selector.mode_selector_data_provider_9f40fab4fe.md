# gui.impl.lobby.mode_selector.mode_selector_data_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.lobby.mode_selector.mode_selector_data_provider
- **Objects:** 166
- **Updated:** 2026-12-02 11:12:42

## Objects

### gui.impl.lobby.mode_selector.mode_selector_data_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "EpicModeSelectorItem", 
    "IGlobalListener", 
    "ILobbyContext", 
    "MapboxModeSelectorItem", 
    "ModeSelectorColumns", 
    "ModeSelectorDataProvider", 
    "ModeSelectorLegacyItem", 
    "OrderedDict", 
    "PREBATTLE_ACTION_NAME", 
    "RandomModeSelectorItem", 
    "RankedModeSelectorItem", 
    "SafeEvent", 
    "SpecModeSelectorItem", 
    "StrongholdsModeSelectorItem", 
    "TrainingsModeSelectorItem", 
    "WinbackModeSelectorItem", 
    "_logger", 
    "battle_selector_items", 
    "collectModeSelectorItem", 
    "defaultdict", 
    "dependency", 
    "g_prbLoader", 
    "logging", 
    "registerModeSelectorItem", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_CARD_VISUAL_TYPE", 
    "_EpicModeSelectorItem__epicController", 
    "_EpicModeSelectorItem__fillViewModel", 
    "_EpicModeSelectorItem__onEpicUpdate", 
    "_EpicModeSelectorItem__onEventEnded", 
    "_EpicModeSelectorItem__resetViewModel", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_isInfoIconVisible", 
    "_onDisposing", 
    "_onInitializing", 
    "handleClick", 
    "handleInfoPageClick", 
    "isSelectable", 
    "isVisible"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._EpicModeSelectorItem__fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._EpicModeSelectorItem__onEpicUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._EpicModeSelectorItem__onEventEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._EpicModeSelectorItem__resetViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._isInfoIconVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._onDisposing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem.handleClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem.handleInfoPageClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem.isSelectable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext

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

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_CARD_VISUAL_TYPE", 
    "_MapboxModeSelectorItem__fillViewModel", 
    "_MapboxModeSelectorItem__getCurrentSeasonDate", 
    "_MapboxModeSelectorItem__getDate", 
    "_MapboxModeSelectorItem__getNotActiveStatus", 
    "_MapboxModeSelectorItem__mapboxCtrl", 
    "_MapboxModeSelectorItem__onPrimeTimeStatusUpdate", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_isInfoIconVisible", 
    "_isNeedToHideCard", 
    "_onDisposing", 
    "_onInitializing", 
    "calendarTooltipText", 
    "handleClick", 
    "handleInfoPageClick", 
    "isSelectable"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._MapboxModeSelectorItem__fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._MapboxModeSelectorItem__getCurrentSeasonDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._MapboxModeSelectorItem__getDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, date)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._MapboxModeSelectorItem__getNotActiveStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._MapboxModeSelectorItem__onPrimeTimeStatusUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._isInfoIconVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._isNeedToHideCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._onDisposing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem.calendarTooltipText

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem.handleClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem.handleInfoPageClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem.isSelectable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorColumns

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "COLUMN_0", 
    "COLUMN_1", 
    "COLUMN_2", 
    "COLUMN_3", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorColumns._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorColumns"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "MAX_COLUMN_SIZE", 
    "_ModeSelectorDataProvider__createItems", 
    "_ModeSelectorDataProvider__getItems", 
    "_ModeSelectorDataProvider__initializeItem", 
    "_ModeSelectorDataProvider__lobbyContext", 
    "_ModeSelectorDataProvider__onServerSettingsChange", 
    "_clearItem", 
    "_clearItems", 
    "_getModeSelectorLegacyItem", 
    "_getSelectedItem", 
    "_initializeModeSelectorItems", 
    "_items", 
    "_onCardChangeHandler", 
    "_updateItems", 
    "_updateItemsPosition", 
    "_updateSelection", 
    "dispose", 
    "forceRefresh", 
    "getItemByIndex", 
    "hasNewIndicator", 
    "isDemoButtonEnabled", 
    "isDemonstrator", 
    "itemList", 
    "onListChanged", 
    "onPrbEntitySwitched", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._ModeSelectorDataProvider__createItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._ModeSelectorDataProvider__getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._ModeSelectorDataProvider__initializeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._ModeSelectorDataProvider__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._clearItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._clearItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._getModeSelectorLegacyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (modeName, selectorItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._getSelectedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._initializeModeSelectorItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._onCardChangeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._updateItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._updateItemsPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._updateSelection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.forceRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.getItemByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.hasNewIndicator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.isDemoButtonEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.isDemonstrator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.itemList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (modeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_getIsNew", 
    "_legacySelectorItem", 
    "_onInitializing", 
    "getFactory", 
    "isSelectable", 
    "isVisible", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem._getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem._getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem.getFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem.isSelectable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem.modeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.PREBATTLE_ACTION_NAME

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_CARD_VISUAL_TYPE", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onInitializing", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem._VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_CARD_VISUAL_TYPE", 
    "_RankedModeSelectorItem__fillRankData", 
    "_RankedModeSelectorItem__fillRankedWidget", 
    "_RankedModeSelectorItem__getRankedBattlesSeasonName", 
    "_RankedModeSelectorItem__getRankedName", 
    "_RankedModeSelectorItem__getRankedNotActiveStatus", 
    "_RankedModeSelectorItem__getTimeLeft", 
    "_RankedModeSelectorItem__onGameModeUpdated", 
    "_RankedModeSelectorItem__rankedBattleController", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getDisabledTooltipText", 
    "_onDisposing", 
    "_onInitializing", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__fillRankData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__fillRankedWidget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__getRankedBattlesSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__getRankedName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__getRankedNotActiveStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__onGameModeUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem"
}

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._getDisabledTooltipText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._onDisposing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_data_provider.SafeEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "Event.Event"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_SpecModeSelectorItem__guiLoader", 
    "_SpecModeSelectorItem__onListReceived", 
    "_SpecModeSelectorItem__requester", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_onDisposing", 
    "_onInitializing", 
    "handleClick"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem._SpecModeSelectorItem__onListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem._getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem._onDisposing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem.handleClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_StrongholdsModeSelectorItem__clanInfoUpdateHandler", 
    "_StrongholdsModeSelectorItem__resolveClanText", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onDisposing", 
    "_onInitializing"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem._StrongholdsModeSelectorItem__clanInfoUpdateHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem._StrongholdsModeSelectorItem__resolveClanText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem._onDisposing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_TrainingsModeSelectorItem__requester", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onDisposing", 
    "_onInitializing", 
    "_onListReceived"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem._onDisposing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem._onListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_WinbackModeSelectorItem__fillCardModel", 
    "_WinbackModeSelectorItem__onAccountSettingsChanging", 
    "_WinbackModeSelectorItem__onModeSelectorPopoverEvent", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isInfoIconVisible", 
    "_onDisposing", 
    "_onInitializing", 
    "getViewModel", 
    "isSelected", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.random_mode_selector_item.RandomModeSelectorItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._WinbackModeSelectorItem__fillCardModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._WinbackModeSelectorItem__onAccountSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._WinbackModeSelectorItem__onModeSelectorPopoverEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._isInfoIconVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._onDisposing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem.isSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem.modeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.impl.lobby.mode_selector.mode_selector_data_provider.collectModeSelectorItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbActionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_data_provider.defaultdict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.mode_selector_data_provider.registerModeSelectorItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbActionName, itemCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.mode_selector.mode_selector_data_provider.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.defaultdict - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.defaultdict.copy (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem.calendarTooltipText (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem.handleClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._MapboxModeSelectorItem__getNotActiveStatus (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem.handleInfoPageClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem.isSelectable (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._MapboxModeSelectorItem__onPrimeTimeStatusUpdate (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._MapboxModeSelectorItem__getDate (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._isInfoIconVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._MapboxModeSelectorItem__fillViewModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._MapboxModeSelectorItem__getCurrentSeasonDate (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.MapboxModeSelectorItem._isNeedToHideCard (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.RandomModeSelectorItem._VIEW_MODEL (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem._StrongholdsModeSelectorItem__clanInfoUpdateHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem._StrongholdsModeSelectorItem__resolveClanText (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.StrongholdsModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem._onListReceived (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.TrainingsModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__onGameModeUpdated (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__getTimeLeft (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__fillRankData (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__getRankedNotActiveStatus (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._getDisabledTooltipText (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__getRankedBattlesSeasonName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._VIEW_MODEL (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__getRankedName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.RankedModeSelectorItem._RankedModeSelectorItem__fillRankedWidget (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.random_mode_selector_item.RandomModeSelectorItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem.modeName (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem.getViewModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._WinbackModeSelectorItem__onAccountSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._isInfoIconVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._WinbackModeSelectorItem__fillCardModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem.isSelected (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.WinbackModeSelectorItem._WinbackModeSelectorItem__onModeSelectorPopoverEvent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorColumns - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorColumns - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorColumns._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._ModeSelectorDataProvider__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._updateItemsPosition (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._ModeSelectorDataProvider__getItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.getItemByIndex (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.isDemonstrator (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._ModeSelectorDataProvider__initializeItem (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._updateItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.hasNewIndicator (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._ModeSelectorDataProvider__createItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.forceRefresh (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._updateSelection (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.isDemoButtonEnabled (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._initializeModeSelectorItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.dispose (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._getModeSelectorLegacyItem (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._getSelectedItem (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._clearItem (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.select (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._clearItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider._onCardChangeHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorDataProvider.itemList (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem.handleClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem._SpecModeSelectorItem__onListReceived (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.SpecModeSelectorItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem.handleClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem.handleInfoPageClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem.isSelectable (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._EpicModeSelectorItem__onEventEnded (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._EpicModeSelectorItem__resetViewModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._isInfoIconVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._VIEW_MODEL (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._EpicModeSelectorItem__fillViewModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem._EpicModeSelectorItem__onEpicUpdate (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.EpicModeSelectorItem.isVisible (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.mode_selector_data_provider - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.SafeEvent - **INHERITS** -> Event.Event (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_data_provider.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)