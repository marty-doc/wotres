# gui.impl.lobby.crew.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crew.states
- **Objects:** 251
- **Updated:** 2026-12-02 11:11:32

## Objects

### gui.impl.lobby.crew.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "BarracksState", 
    "BarracksView", 
    "GuiImplViewLobbyState", 
    "ICrewController", 
    "IGuiLoader", 
    "IItemsCache", 
    "LobbyStateDescription", 
    "MemberChangeState", 
    "MemberChangeView", 
    "NO_SLOT", 
    "NO_TANKMAN", 
    "PersonalCaseState", 
    "QuickTrainingState", 
    "QuickTrainingView", 
    "R", 
    "ScopeTemplates", 
    "SubScopeSubLayerState", 
    "SubScopeTopLayerState", 
    "TankChangeState", 
    "TankChangeView", 
    "TankmanContainerView", 
    "TransitionType", 
    "ViewKey", 
    "_BackNavigationGeneratedNavigationEvent", 
    "_RemovableFromHistoryMixin", 
    "backport", 
    "dependency", 
    "registerStates", 
    "registerTransitions", 
    "showCrewAboutView", 
    "typing"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.BarracksState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.BarracksState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.BarracksState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.BarracksState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.BarracksView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "_BarracksView__berthPrice", 
    "_BarracksView__berthsInPack", 
    "_BarracksView__dataProviders", 
    "_BarracksView__defaultBerthPrice", 
    "_BarracksView__fillCardList", 
    "_BarracksView__filterPanelWidget", 
    "_BarracksView__filterState", 
    "_BarracksView__hasFilters", 
    "_BarracksView__initFilterPanelWidget", 
    "_BarracksView__onBerthsPricesChanged", 
    "_BarracksView__onClickBuyBerth", 
    "_BarracksView__onFilterStateUpdated", 
    "_BarracksView__onInventoryUpdate", 
    "_BarracksView__onJunkTankmanChanged", 
    "_BarracksView__onNewRecruits", 
    "_BarracksView__onNewTankmanHovered", 
    "_BarracksView__onPlayTankmanVoiceover", 
    "_BarracksView__onResetFilters", 
    "_BarracksView__onRetireUndertrained", 
    "_BarracksView__onTankmanDismiss", 
    "_BarracksView__onTankmanRecruit", 
    "_BarracksView__onTankmanSelected", 
    "_BarracksView__onTankmenBerthsCountUpdate", 
    "_BarracksView__onTankmenBufferUpdated", 
    "_BarracksView__recruitsForVisit", 
    "_BarracksView__refreshRecruitsForVisit", 
    "_BarracksView__showHangar", 
    "_BarracksView__tankmenStatsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillRecruitCard", 
    "_fillTankmanCard", 
    "_fillVisibleCards", 
    "_filterState", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_onLoaded", 
    "_onLoading", 
    "_onVehicleLockChanged", 
    "_recruitsProvider", 
    "_tankmenProvider", 
    "_updateJunkTankmenBtn", 
    "createContextMenu", 
    "createToolTipContent", 
    "crewController", 
    "eventsCache", 
    "itemsCache", 
    "restore", 
    "specialSounds", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.BarracksView._BarracksView__fillCardList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.BarracksView._BarracksView__initFilterPanelWidget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onBerthsPricesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onClickBuyBerth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onFilterStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onJunkTankmanChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onNewRecruits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onNewTankmanHovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onPlayTankmanVoiceover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onResetFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onRetireUndertrained

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onTankmanDismiss

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onTankmanRecruit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onTankmanSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onTankmenBerthsCountUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.BarracksView._BarracksView__onTankmenBufferUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.BarracksView._BarracksView__refreshRecruitsForVisit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.BarracksView._BarracksView__showHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.crew.states.BarracksView._fillRecruitCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList, recruitInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.BarracksView._fillTankmanCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.BarracksView._fillVisibleCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.BarracksView._filterState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.BarracksView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.BarracksView._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.states.BarracksView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.states.BarracksView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.BarracksView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.BarracksView._onVehicleLockChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.BarracksView._recruitsProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.BarracksView._tankmenProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.BarracksView._updateJunkTankmenBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.BarracksView.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.states.BarracksView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.BarracksView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.BarracksView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.GuiImplViewLobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_focusView", 
    "_getViewLoadCtx", 
    "_getViewLoadParams", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.GuiImplViewLobbyState._focusView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.GuiImplViewLobbyState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.GuiImplViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.GuiImplViewLobbyState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.GuiImplViewLobbyState._getViewLoadParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.GuiImplViewLobbyState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.GuiImplViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.GuiImplViewLobbyState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.ICrewController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getWidgetData", 
    "onJunkStatusChanged", 
    "setWidgetData"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.states.ICrewController.getWidgetData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.ICrewController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.states.ICrewController.setWidgetData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.ICrewController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.states.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.states.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.crew.states.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.crew.states.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.crew.states.IItemsCache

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

### gui.impl.lobby.crew.states.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.LobbyStateDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.LobbyStateDescription"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_MemberChangeState__crewController", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_focusView", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeState._focusView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "_MemberChangeView__changeRoleAndEquipConfirm", 
    "_MemberChangeView__createTankmanModelByTankman", 
    "_MemberChangeView__equipTankman", 
    "_MemberChangeView__getPopoverGroupSettings", 
    "_MemberChangeView__isChangeRoleDiscountAvailable", 
    "_MemberChangeView__roleChangeDiscountPercent", 
    "_MemberChangeView__updateTankmanData", 
    "_MemberChangeView__updatedRoleChangeCost", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createDataProvider", 
    "_fillRecruitCard", 
    "_fillTankmanCard", 
    "_fillTankmen", 
    "_fillTankmenList", 
    "_fillViewModel", 
    "_fillVisibleCards", 
    "_filterState", 
    "_finalize", 
    "_getCallbacks", 
    "_getDefaultFilters", 
    "_getEvents", 
    "_onChangeSlotIdx", 
    "_onClose", 
    "_onCrewChanged", 
    "_onDataChanged", 
    "_onEmptySlotClick", 
    "_onFilterStateUpdated", 
    "_onItemsCacheSyncCompleted", 
    "_onLoading", 
    "_onPlayRecruitVoiceover", 
    "_onRecruitNewTankman", 
    "_onRecruitSelected", 
    "_onResetFilters", 
    "_onTankmanRestore", 
    "_onTankmanSelected", 
    "_onVehicleLockChanged", 
    "_onWidgetChangeCrewClick", 
    "_recruitsProvider", 
    "_setWidgets", 
    "_tankmenProvider", 
    "itemsCache", 
    "restore", 
    "selectSlot", 
    "specialSounds", 
    "viewModel", 
    "widgetAutoSelectSlot"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewView", 
    "gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__changeRoleAndEquipConfirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newTankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__createTankmanModelByTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__equipTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newTankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__getPopoverGroupSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__isChangeRoleDiscountAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__roleChangeDiscountPercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__updateTankmanData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__updatedRoleChangeCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._createDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._fillRecruitCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList, recruitInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._fillTankmanCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.MemberChangeView._fillTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList, limit, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.MemberChangeView._fillTankmenList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.MemberChangeView._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._fillVisibleCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._filterState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.states.MemberChangeView._getDefaultFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.states.MemberChangeView._onChangeSlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._onClose

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._onCrewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._onDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._onEmptySlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._onFilterStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._onItemsCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._onPlayRecruitVoiceover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._onRecruitNewTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.MemberChangeView._onRecruitSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._onResetFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._onTankmanRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.crew.states.MemberChangeView._onTankmanSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.MemberChangeView._onVehicleLockChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, lockReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.MemberChangeView._onWidgetChangeCrewClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, slotIdx, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

### gui.impl.lobby.crew.states.MemberChangeView._recruitsProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView._setWidgets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

### gui.impl.lobby.crew.states.MemberChangeView._tankmenProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.MemberChangeView.selectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.MemberChangeView.widgetAutoSelectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.MemberChangeView"
}

### gui.impl.lobby.crew.states.NO_SLOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.NO_TANKMAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.PersonalCaseState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_PersonalCaseState__crewController", 
    "_focusView", 
    "_onEntered", 
    "_onExited", 
    "compareParams", 
    "getNavigationDescription", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState", 
    "gui.impl.lobby.crew.states._RemovableFromHistoryMixin"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.PersonalCaseState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.PersonalCaseState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.PersonalCaseState._focusView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.PersonalCaseState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.PersonalCaseState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.PersonalCaseState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.PersonalCaseState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.PersonalCaseState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.PersonalCaseState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.PersonalCaseState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.PersonalCaseState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.PersonalCaseState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.PersonalCaseState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.PersonalCaseState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.PersonalCaseState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.PersonalCaseState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.QuickTrainingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_QuickTrainingState__crewController", 
    "_focusView", 
    "_onEntered", 
    "_onExited", 
    "compareParams", 
    "getNavigationDescription", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState", 
    "gui.impl.lobby.crew.states._RemovableFromHistoryMixin"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.QuickTrainingState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingState"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.QuickTrainingState._focusView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingState"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.QuickTrainingState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingState"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.QuickTrainingState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingState"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.QuickTrainingState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingState"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.QuickTrainingState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingState"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.QuickTrainingState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingState"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.QuickTrainingState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingState"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.QuickTrainingView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_getCallbacks", 
    "_getComponents", 
    "_getContext", 
    "_getCrewWidgetBaseData", 
    "_getEvents", 
    "_getInteractionControllerCls", 
    "_goToProfile", 
    "_onAbout", 
    "_onCardMouseLeave", 
    "_onEmptySlotClick", 
    "_onFreeXpChange", 
    "_onGoodiesUpdate", 
    "_onInventoryChange", 
    "_onLoaded", 
    "_onLoading", 
    "_onTankmanSlotAutoSelect", 
    "_onTankmanSlotClick", 
    "onBringToFront", 
    "setSelectedTman", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ContainerBase", 
    "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.QuickTrainingView._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.QuickTrainingView._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.QuickTrainingView._getComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView"
}

### gui.impl.lobby.crew.states.QuickTrainingView._getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.states.QuickTrainingView._getCrewWidgetBaseData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView"
}

### gui.impl.lobby.crew.states.QuickTrainingView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.states.QuickTrainingView._getInteractionControllerCls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.states.QuickTrainingView._goToProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.QuickTrainingView._onAbout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.QuickTrainingView._onCardMouseLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Controls and Input

### gui.impl.lobby.crew.states.QuickTrainingView._onEmptySlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.QuickTrainingView._onFreeXpChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.QuickTrainingView._onGoodiesUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.crew.states.QuickTrainingView._onInventoryChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.QuickTrainingView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.QuickTrainingView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.QuickTrainingView._onTankmanSlotAutoSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.QuickTrainingView._onTankmanSlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.QuickTrainingView.onBringToFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.QuickTrainingView.setSelectedTman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.QuickTrainingView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.R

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

### gui.impl.lobby.crew.states.SubScopeSubLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.SubScopeSubLayerState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.SubScopeSubLayerState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.SubScopeSubLayerState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.SubScopeSubLayerState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.SubScopeTopLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.SubScopeTopLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.SubScopeTopLayerState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.SubScopeTopLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.SubScopeTopLayerState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.SubScopeTopLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.SubScopeTopLayerState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.TankChangeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_TankChangeState__crewController", 
    "_focusView", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState", 
    "gui.impl.lobby.crew.states._RemovableFromHistoryMixin"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeState._focusView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "_TankChangeView__dataProvider", 
    "_TankChangeView__fillVehicleList", 
    "_TankChangeView__filterState", 
    "_TankChangeView__isValidForTraining", 
    "_TankChangeView__selectedTmanInvID", 
    "_TankChangeView__tankman", 
    "_TankChangeView__updateModelsData", 
    "_TankChangeView__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_clear", 
    "_fillViewModel", 
    "_filterPanelWidget", 
    "_finalize", 
    "_findWidgetSlotNextIdx", 
    "_getCallbacks", 
    "_getEvents", 
    "_onEmptySlotClick", 
    "_onFilterStateUpdated", 
    "_onInventoryUpdate", 
    "_onLoading", 
    "_onMembersUpdate", 
    "_onResetFilters", 
    "_onTankmanSlotAutoSelect", 
    "_onTankmanSlotClick", 
    "_onVehicleSelected", 
    "_onVehicleUpdated", 
    "_setWidgets", 
    "createToolTip", 
    "getFilterTypeVehicle", 
    "getTooltipData", 
    "itemsCache", 
    "platoonCtrl", 
    "restore", 
    "selectedTmanInvID", 
    "tankman", 
    "vehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewView"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeView._TankChangeView__fillVehicleList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.TankChangeView._TankChangeView__isValidForTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeView._TankChangeView__updateModelsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeView._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeView._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeView._findWidgetSlotNextIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIDX)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

### gui.impl.lobby.crew.states.TankChangeView._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.states.TankChangeView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.crew.states.TankChangeView._onEmptySlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeView._onFilterStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeView._onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeView._onMembersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeView._onResetFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeView._onTankmanSlotAutoSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeView._onTankmanSlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanInvID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeView._onVehicleSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.TankChangeView._onVehicleUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.TankChangeView._setWidgets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

### gui.impl.lobby.crew.states.TankChangeView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeView.getFilterTypeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.TankChangeView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeView.selectedTmanInvID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeView.tankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankChangeView.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.TankChangeView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.TankChangeView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "_TankmanContainerView__changeTab", 
    "_TankmanContainerView__createTab", 
    "_TankmanContainerView__getNewSkinsAmount", 
    "_TankmanContainerView__onAccountSettingsChanging", 
    "_TankmanContainerView__selectTankman", 
    "_TankmanContainerView__stopAnimations", 
    "_TankmanContainerView__updateNewSkinsCounter", 
    "_TankmanContainerView__updateTabs", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_activeTab", 
    "_createdTabs", 
    "_fillViewModel", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_isAnimationEnabled", 
    "_isContentHidden", 
    "_onClose", 
    "_onEmptySlotAutoSelect", 
    "_onEmptySlotClick", 
    "_onFocus", 
    "_onLoading", 
    "_onSkinsUpdate", 
    "_onTabChange", 
    "_onTankmanSlotAutoSelect", 
    "_onTankmanSlotClick", 
    "_setBackButtonLabel", 
    "_setWidgets", 
    "_tankmanInvID", 
    "currentTabId", 
    "gui", 
    "itemsCache", 
    "onTabChanged", 
    "paramsView", 
    "setAnimationInProgress", 
    "toggleContentVisibility", 
    "updateTTCWithSkillName", 
    "updateTabId", 
    "updateTankmanId", 
    "vehicleID", 
    "viewModel", 
    "widgetAutoSelectSlot"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewView"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__changeTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__createTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__getNewSkinsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__onAccountSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__selectTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__stopAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Animation, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__updateNewSkinsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Statistics and Analytics, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__updateTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.states.TankmanContainerView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView._onClose

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView._onEmptySlotAutoSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView._onEmptySlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView._onSkinsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView._onTabChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView._onTankmanSlotAutoSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanInvID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView._onTankmanSlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanInvID, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView._setBackButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView._setWidgets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

### gui.impl.lobby.crew.states.TankmanContainerView.currentTabId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView.setAnimationInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Animation, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView.toggleContentVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Detection and Visibility, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView.updateTTCWithSkillName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView.updateTabId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView.updateTankmanId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.states.TankmanContainerView.widgetAutoSelectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states.TankmanContainerView"
}

### gui.impl.lobby.crew.states.TransitionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "EXTERNAL", 
    "INTERNAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.TransitionType._member_type_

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
  "owner_class": "gui.impl.lobby.crew.states.TransitionType"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.states.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states._BackNavigationGeneratedNavigationEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events.NavigationEvent"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.states._RemovableFromHistoryMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "canBeRemovedFromHistory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states._RemovableFromHistoryMixin.canBeRemovedFromHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.states._RemovableFromHistoryMixin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.states.showCrewAboutView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (navigateFrom=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

## Relationships

- gui.impl.lobby.crew.states.SubScopeTopLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.crew.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.SubScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.crew.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.SubScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.crew.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.SubScopeTopLayerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.crew.states.BarracksState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.crew.states - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.impl.lobby.crew.states.QuickTrainingView - **INHERITS** -> gui.impl.lobby.container_views.base.components.ContainerBase (Runtime class __bases__)
- gui.impl.lobby.crew.states.QuickTrainingView - **INHERITS** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView (Runtime class __bases__)
- gui.impl.lobby.crew.states.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingView.onBringToFront (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.QuickTrainingView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.states.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingView.setSelectedTman (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingView._onFreeXpChange (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingView._onGoodiesUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingView._onTankmanSlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingView._getComponents (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingView._getInteractionControllerCls (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingView._goToProfile (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingView._onInventoryChange (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingView._onCardMouseLeave (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingView._onTankmanSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingView._onEmptySlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingView._getCrewWidgetBaseData (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingView._onAbout (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingView._getContext (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **INHERITS** -> gui.impl.lobby.crew.base_crew_view.BaseCrewView (Runtime class __bases__)
- gui.impl.lobby.crew.states.MemberChangeView - **INHERITS** -> gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView (Runtime class __bases__)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._setWidgets (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._fillTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._onPlayRecruitVoiceover (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._fillVisibleCards (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.MemberChangeView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._onItemsCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._createDataProvider (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView.widgetAutoSelectSlot (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._onClose (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.MemberChangeView._recruitsProvider (Runtime property descriptor)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._onEmptySlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._onWidgetChangeCrewClick (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._onChangeSlotIdx (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.MemberChangeView._filterState (Runtime property descriptor)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._onVehicleLockChanged (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__equipTankman (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._fillTankmenList (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.MemberChangeView._tankmenProvider (Runtime property descriptor)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._fillRecruitCard (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._onTankmanSelected (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__createTankmanModelByTankman (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._onRecruitSelected (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._onRecruitNewTankman (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__roleChangeDiscountPercent (Runtime property descriptor)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._getDefaultFilters (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._onResetFilters (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__changeRoleAndEquipConfirm (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._onDataChanged (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._onCrewChanged (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__isChangeRoleDiscountAvailable (Runtime property descriptor)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__updateTankmanData (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__updatedRoleChangeCost (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._MemberChangeView__getPopoverGroupSettings (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._fillTankmanCard (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._onFilterStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView._onTankmanRestore (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeView.selectSlot (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.crew.states.TankChangeState - **INHERITS** -> gui.impl.lobby.crew.states._RemovableFromHistoryMixin (Runtime class __bases__)
- gui.impl.lobby.crew.states.TankChangeState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeState._focusView (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeState._onExited (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeState._onEntered (Runtime class dictionary)
- gui.impl.lobby.crew.states.ICrewController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.states.ICrewController - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.ICrewController.setWidgetData (Runtime class dictionary)
- gui.impl.lobby.crew.states.ICrewController - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.ICrewController.getWidgetData (Runtime class dictionary)
- gui.impl.lobby.crew.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.states._BackNavigationGeneratedNavigationEvent - **INHERITS** -> gui.shared.events.NavigationEvent (Runtime class __bases__)
- gui.impl.lobby.crew.states._RemovableFromHistoryMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.states._RemovableFromHistoryMixin - **DECLARES_METHOD** -> gui.impl.lobby.crew.states._RemovableFromHistoryMixin.canBeRemovedFromHistory (Runtime class dictionary)
- gui.impl.lobby.crew.states.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.states.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.states.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.states.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.states.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.states.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.states.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.states.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.states.GuiImplViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.crew.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- gui.impl.lobby.crew.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- gui.impl.lobby.crew.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.crew.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **INHERITS** -> gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView (Runtime class __bases__)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._BarracksView__onResetFilters (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._onVehicleLockChanged (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.BarracksView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._BarracksView__onFilterStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._BarracksView__onPlayTankmanVoiceover (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._BarracksView__onRetireUndertrained (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._BarracksView__onBerthsPricesChanged (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._fillRecruitCard (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._BarracksView__onClickBuyBerth (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.BarracksView._recruitsProvider (Runtime property descriptor)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._BarracksView__fillCardList (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._updateJunkTankmenBtn (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._BarracksView__initFilterPanelWidget (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.BarracksView._filterState (Runtime property descriptor)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._fillVisibleCards (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._BarracksView__onTankmanDismiss (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.BarracksView._tankmenProvider (Runtime property descriptor)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._BarracksView__onTankmenBerthsCountUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._BarracksView__onInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._BarracksView__onTankmanRecruit (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._BarracksView__onNewTankmanHovered (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._BarracksView__onJunkTankmanChanged (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._BarracksView__onTankmenBufferUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._fillTankmanCard (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._BarracksView__onTankmanSelected (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._BarracksView__refreshRecruitsForVisit (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._BarracksView__onNewRecruits (Runtime class dictionary)
- gui.impl.lobby.crew.states.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.BarracksView._BarracksView__showHangar (Runtime class dictionary)
- gui.impl.lobby.crew.states.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.crew.states.TransitionType - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TransitionType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.crew.states.MemberChangeState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeState._focusView (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeState._onExited (Runtime class dictionary)
- gui.impl.lobby.crew.states.MemberChangeState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.MemberChangeState._onEntered (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.crew.states.QuickTrainingState - **INHERITS** -> gui.impl.lobby.crew.states._RemovableFromHistoryMixin (Runtime class __bases__)
- gui.impl.lobby.crew.states.QuickTrainingState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingState.compareParams (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingState._focusView (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingState._onExited (Runtime class dictionary)
- gui.impl.lobby.crew.states.QuickTrainingState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.QuickTrainingState._onEntered (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView - **INHERITS** -> gui.impl.lobby.crew.base_crew_view.BaseCrewView (Runtime class __bases__)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeView._setWidgets (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeView._onEmptySlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.TankChangeView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeView._onVehicleUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.TankChangeView.selectedTmanInvID (Runtime property descriptor)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeView._TankChangeView__isValidForTraining (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeView._onTankmanSlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeView._TankChangeView__updateModelsData (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeView._TankChangeView__fillVehicleList (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeView._onResetFilters (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.TankChangeView.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.TankChangeView.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeView.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeView._clear (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeView._onVehicleSelected (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeView._onInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeView._onMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeView.getFilterTypeVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeView._onTankmanSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeView._onFilterStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankChangeView._findWidgetSlotNextIdx (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **INHERITS** -> gui.impl.lobby.crew.base_crew_view.BaseCrewView (Runtime class __bases__)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView._setWidgets (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView._onEmptySlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.TankmanContainerView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView._onClose (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView._onTabChange (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__getNewSkinsAmount (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__stopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView._onTankmanSlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.TankmanContainerView.currentTabId (Runtime property descriptor)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView.widgetAutoSelectSlot (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView.updateTankmanId (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__createTab (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView._onSkinsUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView.updateTabId (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__updateNewSkinsCounter (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView._setBackButtonLabel (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView.setAnimationInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__changeTab (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView.toggleContentVisibility (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView.updateTTCWithSkillName (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView._onFocus (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__selectTankman (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__onAccountSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView._onEmptySlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView._onTankmanSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.states.TankmanContainerView - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.TankmanContainerView._TankmanContainerView__updateTabs (Runtime class dictionary)
- gui.impl.lobby.crew.states.PersonalCaseState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.crew.states.PersonalCaseState - **INHERITS** -> gui.impl.lobby.crew.states._RemovableFromHistoryMixin (Runtime class __bases__)
- gui.impl.lobby.crew.states.PersonalCaseState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.PersonalCaseState.compareParams (Runtime class dictionary)
- gui.impl.lobby.crew.states.PersonalCaseState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.PersonalCaseState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.crew.states.PersonalCaseState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.PersonalCaseState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.crew.states.PersonalCaseState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.PersonalCaseState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.crew.states.PersonalCaseState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.PersonalCaseState._focusView (Runtime class dictionary)
- gui.impl.lobby.crew.states.PersonalCaseState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.PersonalCaseState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.crew.states.PersonalCaseState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.PersonalCaseState._onExited (Runtime class dictionary)
- gui.impl.lobby.crew.states.PersonalCaseState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.PersonalCaseState._onEntered (Runtime class dictionary)
- gui.impl.lobby.crew.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.crew.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.crew.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.crew.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.crew.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.crew.states - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.crew.states.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.crew.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.crew.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.crew.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.crew.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.crew.states.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.crew.states.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.crew.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.crew.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.crew.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.crew.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.states.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.crew.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.states.LobbyStateDescription - **DECLARES_METHOD** -> gui.impl.lobby.crew.states.LobbyStateDescription.Info (Runtime class dictionary)
- gui.impl.lobby.crew.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)