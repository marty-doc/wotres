# gui.impl.lobby.crew.barracks_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crew.barracks_view
- **Objects:** 331
- **Updated:** 2026-12-02 11:11:15

## Objects

### gui.impl.lobby.crew.barracks_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/barracks_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 60, 
  "attribute_names": [
    "BARRACKS_CONSTANTS", 
    "BackportContextMenuWindow", 
    "BarracksView", 
    "BarracksViewModel", 
    "BaseTankmanListView", 
    "BunksConfirmDiscountTooltip", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "CompoundDataProvider", 
    "CrewBannerWidget", 
    "Currency", 
    "FilterPanelType", 
    "FilterPanelWidget", 
    "FilterState", 
    "GUI_ITEM_TYPE", 
    "ICrewController", 
    "IEventsCache", 
    "IItemsCache", 
    "IRestoreController", 
    "ISpecialSoundCtrl", 
    "Persistor", 
    "R", 
    "RecruitsDataProvider", 
    "RetireUndertrainedTooltip", 
    "SEARCH_MAX_LENGTH", 
    "TankmanKind", 
    "TankmanModel", 
    "TankmenDataProvider", 
    "ViewFlags", 
    "ViewSettings", 
    "args2params", 
    "backport", 
    "createContextMenuData", 
    "dependency", 
    "dialogs", 
    "g_playerEvents", 
    "getBethsSlotsCount", 
    "getNationSettings", 
    "getTankmanKindSettings", 
    "getTankmanRoleSettings", 
    "getVehicleGradeSettings", 
    "getVehicleTierSettings", 
    "getVehicleTypeSettings", 
    "nations", 
    "recruit_helper", 
    "restore_contoller", 
    "setRecruitTankmanModel", 
    "setTankmanModel", 
    "setTmanSkillsModel", 
    "showHangar", 
    "showJunkTankmenConversion", 
    "showPersonalCase", 
    "showRecruitWindow", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BARRACKS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "LOCATION_FILTERS", 
    "LOCATION_FILTER_BARRACKS", 
    "LOCATION_FILTER_BARRACKS_AND_TANKS", 
    "LOCATION_FILTER_DISMISSED", 
    "LOCATION_FILTER_NOT_RECRUITED", 
    "LOCATION_FILTER_TANKS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BackportContextMenuWindow__appLoader", 
    "_BackportContextMenuWindow__contextMenuData", 
    "_BackportContextMenuWindow__contextMenuHideHandler", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow"
}

### gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow"
}

### gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow"
}

### gui.impl.lobby.crew.barracks_view.BarracksView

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

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__fillCardList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__initFilterPanelWidget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onBerthsPricesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onClickBuyBerth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onFilterStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onJunkTankmanChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onNewRecruits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onNewTankmanHovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onPlayTankmanVoiceover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onResetFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onRetireUndertrained

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onTankmanDismiss

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onTankmanRecruit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onTankmanSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onTankmenBerthsCountUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onTankmenBufferUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__refreshRecruitsForVisit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__showHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.crew.barracks_view.BarracksView._fillRecruitCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList, recruitInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksView._fillTankmanCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BarracksView._fillVisibleCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksView._filterState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksView._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.BarracksView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.BarracksView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksView._onVehicleLockChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BarracksView._recruitsProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksView._tankmenProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BarracksView._updateJunkTankmenBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BarracksView.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.barracks_view.BarracksView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_initialize", 
    "berthsAmount", 
    "getBerthsAmountType", 
    "getHasFilters", 
    "getHasUndertrainedCrewMembers", 
    "getIsBannerVisible", 
    "getIsBerthsOnSale", 
    "getIsCleanButtonEnabled", 
    "getItemsAmount", 
    "getItemsOffset", 
    "getTankmanList", 
    "getTankmanListType", 
    "onBuyBerth", 
    "onLoadCards", 
    "onNewTankmanHovered", 
    "onPlayTankmanVoiceover", 
    "onResetFilters", 
    "onRetireUndertrained", 
    "onTankmanDismiss", 
    "onTankmanRecruit", 
    "onTankmanRestore", 
    "onTankmanSelected", 
    "setHasFilters", 
    "setHasUndertrainedCrewMembers", 
    "setIsBannerVisible", 
    "setIsBerthsOnSale", 
    "setIsCleanButtonEnabled", 
    "setItemsAmount", 
    "setItemsOffset", 
    "setTankmanList", 
    "showHangar"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.berthsAmount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.getBerthsAmountType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.getHasFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.getHasUndertrainedCrewMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.getIsBannerVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.getIsBerthsOnSale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.getIsCleanButtonEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.getItemsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.getItemsOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.getTankmanList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.getTankmanListType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.setHasFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.setHasUndertrainedCrewMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.setIsBannerVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.setIsBerthsOnSale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.setIsCleanButtonEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.setItemsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.setItemsOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BarracksViewModel.setTankmanList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BarracksViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillRecruitCard", 
    "_fillRecruits", 
    "_fillTankmanCard", 
    "_fillTankmen", 
    "_fillVisibleCards", 
    "_filterState", 
    "_finalize", 
    "_getEvents", 
    "_onLoadCards", 
    "_onPlayVoiceover", 
    "_onTankmanRestore", 
    "_onTankmenBufferUpdated", 
    "_recruitsProvider", 
    "_tankmenProvider", 
    "appLoader", 
    "createToolTip", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._fillRecruitCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList, recruitInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._fillRecruits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList, limit, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._fillTankmanCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._fillTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList, limit, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._fillVisibleCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._filterState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._onLoadCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._onPlayVoiceover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, recruitID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._onTankmanRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._onTankmenBufferUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._recruitsProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView._tankmenProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BaseTankmanListView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.BunksConfirmDiscountTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_BunksConfirmDiscountTooltip__bunksCount", 
    "_BunksConfirmDiscountTooltip__isEnough", 
    "_BunksConfirmDiscountTooltip__newCost", 
    "_BunksConfirmDiscountTooltip__oldCost", 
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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BunksConfirmDiscountTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.BunksConfirmDiscountTooltip"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.BunksConfirmDiscountTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.BunksConfirmDiscountTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.CONTEXT_MENU_HANDLER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "BASE_CLAN", 
    "BASE_USER", 
    "BATTLE_RESULTS_USER", 
    "BATTLE_ROYALE_VEHICLE", 
    "BLUEPRINT_VEHICLE", 
    "BR_BATTLE_RESULT_CONTEXT_MENU", 
    "CHANNEL_LIST", 
    "COMP_LEADERBOARD_USER", 
    "CONTACTS_GROUP", 
    "CREW_MEMBER", 
    "CREW_TANKMAN", 
    "CUSTOMIZATION_ITEM", 
    "CUSTOM_USER", 
    "FORT_BUILDING", 
    "PLAYER_CONTACTS", 
    "POST_PROGRESSION_VEHICLE", 
    "PREBATTLE_USER", 
    "PROFILE_VEHICLE", 
    "QT_CREW_MEMBER", 
    "RESEARCH_ITEM", 
    "RESEARCH_VEHICLE", 
    "SHOP", 
    "STORAGE_BLUEPRINTS_ITEM", 
    "STORAGE_BONS_ITEM", 
    "STORAGE_CREW_BOOKS_ITEM", 
    "STORAGE_CREW_BOOKS_NO_SALE_ITEM", 
    "STORAGE_CUSTOMZIZATION_ITEM", 
    "STORAGE_DEMOUNT_KIT_ITEM", 
    "STORAGE_EQUIPMENT_ITEM", 
    "STORAGE_FOR_SELL_ITEM", 
    "STORAGE_MENTORING_LICENSE_ITEM", 
    "STORAGE_MODULES_SHELLS_ITEM", 
    "STORAGE_OPTIONAL_DEVICE_ITEM", 
    "STORAGE_OPTIONAL_MODERNIZED_DEVICE_ITEM", 
    "STORAGE_RECERTIFICATION_FORM_ITEM", 
    "STORAGE_VEHICLES_REGULAR_ITEM", 
    "STORAGE_VEHICLES_RENTED_ITEM", 
    "STORAGE_VEHICLES_RESTORE_ITEM", 
    "STORE_VEHICLE", 
    "STRONGHOLD_USER", 
    "TANK_SETUP_BATTLE_ABILITY_ITEM", 
    "TANK_SETUP_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_BATTLE_BOOSTER_ITEM", 
    "TANK_SETUP_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_CONSUMABLE_ITEM", 
    "TANK_SETUP_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_HANGAR_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_HANGAR_SHELL_SLOT", 
    "TANK_SETUP_MODULE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_SHELL_ITEM", 
    "TANK_SETUP_SHELL_SLOT", 
    "TECHNICAL_MAINTENANCE", 
    "UNIT_USER", 
    "VEHICLE", 
    "VEH_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.crew.barracks_view.CompoundDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onProviderDataChanged", 
    "initialItemsCount", 
    "itemsCount", 
    "reinit", 
    "subscribe", 
    "unsubscribe", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.CompoundDataProvider._onProviderDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.CompoundDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.CompoundDataProvider.initialItemsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.CompoundDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.CompoundDataProvider.itemsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.CompoundDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.CompoundDataProvider.reinit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.CompoundDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.CompoundDataProvider.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.CompoundDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.CompoundDataProvider.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.CompoundDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.CompoundDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.CompoundDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.CrewBannerWidget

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

### gui.impl.lobby.crew.barracks_view.CrewBannerWidget.LAYOUT_ID

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.CrewBannerWidget"
}

**Additional Topics:** XML and Game Configuration

### gui.impl.lobby.crew.barracks_view.CrewBannerWidget._CrewBannerWidget__onFill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.CrewBannerWidget"
}

### gui.impl.lobby.crew.barracks_view.CrewBannerWidget._CrewBannerWidget__onReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.CrewBannerWidget"
}

### gui.impl.lobby.crew.barracks_view.CrewBannerWidget._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.CrewBannerWidget"
}

### gui.impl.lobby.crew.barracks_view.CrewBannerWidget.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.CrewBannerWidget"
}

### gui.impl.lobby.crew.barracks_view.CrewBannerWidget.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.CrewBannerWidget"
}

### gui.impl.lobby.crew.barracks_view.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.barracks_view.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.Currency"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.crew.barracks_view.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.Currency"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.barracks_view.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.Currency"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.barracks_view.FilterPanelType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BARRACKS", 
    "DEFAULT", 
    "MEMBERCHANGE", 
    "PERSONALDATA", 
    "TANKCHANGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.barracks_view.FilterPanelType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelType"
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_FilterPanelWidget__amountInfo", 
    "_FilterPanelWidget__fillModel", 
    "_FilterPanelWidget__hasDiscountAlert", 
    "_FilterPanelWidget__isSearchEnabled", 
    "_FilterPanelWidget__mainFilterSettings", 
    "_FilterPanelWidget__onPopoverStateUpdated", 
    "_FilterPanelWidget__onPopoverStatusChanged", 
    "_FilterPanelWidget__onResetFilter", 
    "_FilterPanelWidget__onSearch", 
    "_FilterPanelWidget__onUpdateFilter", 
    "_FilterPanelWidget__panelType", 
    "_FilterPanelWidget__popoverGroupSettings", 
    "_FilterPanelWidget__popoverTitle", 
    "_FilterPanelWidget__popoverTooltipBody", 
    "_FilterPanelWidget__popoverTooltipHeader", 
    "_FilterPanelWidget__popoverView", 
    "_FilterPanelWidget__searchPlaceholder", 
    "_FilterPanelWidget__searchString", 
    "_FilterPanelWidget__searchTooltipBody", 
    "_FilterPanelWidget__searchTooltipHeader", 
    "_FilterPanelWidget__showResetBtn", 
    "_FilterPanelWidget__state", 
    "_FilterPanelWidget__title", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "applyStateToModel", 
    "createPopOver", 
    "hasAppliedFilters", 
    "onPopoverTooltipCreated", 
    "refreshAmountInfo", 
    "resetState", 
    "updateAmountInfo", 
    "updateFilterToggleCounter", 
    "updateHasDiscountAlert", 
    "updatePopoverGroupSettings", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget.LAYOUT_ID

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__fillModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__onPopoverStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__onPopoverStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__onResetFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__onSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__onUpdateFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget.applyStateToModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget.hasAppliedFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget.refreshAmountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget.resetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget.updateAmountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filteredAmount, totalAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget.updateFilterToggleCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterId, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget.updateHasDiscountAlert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasDiscountAlert)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget.updatePopoverGroupSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, popoverGroupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.barracks_view.FilterPanelWidget.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.barracks_view.FilterState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "GROUPS", 
    "_clear", 
    "_reinitState", 
    "clear", 
    "reinit", 
    "searchString", 
    "state", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.FilterState.GROUPS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.FilterState._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.FilterState._reinitState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.FilterState.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.FilterState.reinit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.FilterState.searchString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.FilterState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.FilterState.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID, fieldID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.ICrewController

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

### gui.impl.lobby.crew.barracks_view.ICrewController.getWidgetData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.ICrewController"
}

### gui.impl.lobby.crew.barracks_view.ICrewController.setWidgetData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.ICrewController"
}

### gui.impl.lobby.crew.barracks_view.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.crew.barracks_view.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.crew.barracks_view.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.crew.barracks_view.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.crew.barracks_view.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.crew.barracks_view.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.crew.barracks_view.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.crew.barracks_view.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.crew.barracks_view.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.crew.barracks_view.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.crew.barracks_view.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.crew.barracks_view.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.crew.barracks_view.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.crew.barracks_view.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.crew.barracks_view.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.crew.barracks_view.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.crew.barracks_view.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.crew.barracks_view.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.crew.barracks_view.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.crew.barracks_view.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.crew.barracks_view.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.crew.barracks_view.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.IItemsCache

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

### gui.impl.lobby.crew.barracks_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.IRestoreController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDismissedTankmen", 
    "getMaxTankmenBufferLength", 
    "getTankmenBeingDeleted", 
    "getTankmenDeletedBySelling", 
    "onRestoreChangeNotify", 
    "onTankmenBufferUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.crew.barracks_view.IRestoreController.getDismissedTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IRestoreController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.crew.barracks_view.IRestoreController.getMaxTankmenBufferLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IRestoreController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.crew.barracks_view.IRestoreController.getTankmenBeingDeleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IRestoreController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.crew.barracks_view.IRestoreController.getTankmenDeletedBySelling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.IRestoreController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaMusicSetup", 
    "checkTagForSpecialVoice", 
    "getVoiceoverByTankmanTagOrVehicle", 
    "getVoiceoverSpecialModesByTag", 
    "setPlayerVehicle", 
    "specialVoice"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.arenaMusicSetup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.checkTagForSpecialVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.specialVoice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.Persistor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Persistor__storableState", 
    "load", 
    "save"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.Persistor._Persistor__storableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.Persistor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.Persistor.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.Persistor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.Persistor.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.Persistor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.R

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

### gui.impl.lobby.crew.barracks_view.RecruitsDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getConditionSortCriteria", 
    "_getFilterByLocationCriteria", 
    "_getFilterByNations", 
    "_getFilterByRoles", 
    "_getFiltersList", 
    "_getSearchCriteria", 
    "_getSortKeyCriteria", 
    "_itemsGetter", 
    "newItemsCount"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getConditionSortCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.RecruitsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getFilterByLocationCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.RecruitsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getFilterByNations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.RecruitsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getFilterByRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.RecruitsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getFiltersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.RecruitsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getSearchCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.RecruitsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getSortKeyCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.RecruitsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._itemsGetter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.RecruitsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.RecruitsDataProvider.newItemsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.RecruitsDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.RetireUndertrainedTooltip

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
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.RetireUndertrainedTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.RetireUndertrainedTooltip"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.RetireUndertrainedTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.RetireUndertrainedTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.SEARCH_MAX_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.TankmanKind

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DISMISSED", 
    "RECRUIT", 
    "TANKMAN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanKind._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanKind"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "_initialize", 
    "getCardState", 
    "getDisableIcon", 
    "getDisableReason", 
    "getFullUserName", 
    "getHasPostProgression", 
    "getHasRolePenalty", 
    "getHasVoiceover", 
    "getIconName", 
    "getIsInSkin", 
    "getIsMainActionDisabled", 
    "getIsNew", 
    "getLastSkillLevel", 
    "getLocation", 
    "getNation", 
    "getRecruitGlowImage", 
    "getRecruitID", 
    "getRole", 
    "getSkillsType", 
    "getTankmanID", 
    "getTankmanKind", 
    "getTankmanVehicleInfoType", 
    "getTimeToDismiss", 
    "getVehicleInfoType", 
    "setCardState", 
    "setDisableIcon", 
    "setDisableReason", 
    "setFullUserName", 
    "setHasPostProgression", 
    "setHasRolePenalty", 
    "setHasVoiceover", 
    "setIconName", 
    "setIsInSkin", 
    "setIsMainActionDisabled", 
    "setIsNew", 
    "setLastSkillLevel", 
    "setLocation", 
    "setNation", 
    "setRecruitGlowImage", 
    "setRecruitID", 
    "setRole", 
    "setTankmanID", 
    "setTankmanKind", 
    "setTimeToDismiss", 
    "skills", 
    "tankmanVehicleInfo", 
    "vehicleInfo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.getCardState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.getDisableIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.getDisableReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.getFullUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.getHasPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.barracks_view.TankmanModel.getHasRolePenalty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.getHasVoiceover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.TankmanModel.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.getIsInSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.getIsMainActionDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.getLastSkillLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.getLocation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.getNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.getRecruitGlowImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.getRecruitID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.getRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.getSkillsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.getTankmanID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.getTankmanKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.getTankmanVehicleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.getTimeToDismiss

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.getVehicleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.setCardState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.setDisableIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.setDisableReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.setFullUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.setHasPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.barracks_view.TankmanModel.setHasRolePenalty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.setHasVoiceover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.TankmanModel.setIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.setIsInSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.setIsMainActionDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.setIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.setLastSkillLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.setLocation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.setNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.setRecruitGlowImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.setRecruitID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.setRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.setTankmanID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.setTankmanKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.setTimeToDismiss

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.skills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.tankmanVehicleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.crew.barracks_view.TankmanModel.vehicleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmanModel"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_TankmenDataProvider__applyFilters", 
    "_getConditionSortCriteria", 
    "_getDismissedTankmen", 
    "_getFilterByLocationCriteria", 
    "_getFilterByNationCriteria", 
    "_getFilterByTankmanRoleCriteria", 
    "_getFilterByVehicleCDCriteria", 
    "_getFilterByVehicleGradeCriteria", 
    "_getFilterByVehicleTierCriteria", 
    "_getFilterByVehicleTypeCriteria", 
    "_getFiltersList", 
    "_getInitialFilterCriteria", 
    "_getInventoryTankmen", 
    "_getSearchCriteria", 
    "_itemsGetter", 
    "_locationStateKey", 
    "reinit", 
    "tankmenInBarracksCount"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers._TankmenSortCriteriaMixin", 
    "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._TankmenDataProvider__applyFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getConditionSortCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getDismissedTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByLocationCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByNationCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByTankmanRoleCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByVehicleCDCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByVehicleGradeCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByVehicleTierCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByVehicleTypeCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFiltersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getInitialFilterCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getInventoryTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getSearchCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._itemsGetter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider._locationStateKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider.reinit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.TankmenDataProvider.tankmenInBarracksCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.TankmenDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.ViewFlags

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.ViewFlags"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.ViewSettings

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.barracks_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.barracks_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.barracks_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.barracks_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.barracks_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.barracks_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.barracks_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.barracks_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.barracks_view.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.createContextMenuData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.barracks_view.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.barracks_view.getBethsSlotsCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.getNationSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (customTooltipBody=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.barracks_view.getTankmanKindSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (labelResId=0, options=, dismissedTooltipTargetId=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.barracks_view.getTankmanRoleSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (hasDiscount=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.barracks_view.getVehicleGradeSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (options=, withLocation=False, labelResId=77297, tooltipDynAccessor=ResAccessor(resId=77332, path=R.strings.crew.filter.tooltip.vehicleGrade))

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.barracks_view.getVehicleTierSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (labelResId=77294)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.barracks_view.getVehicleTypeSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (labelResId=77290, customTooltipBody=77329)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.barracks_view.setRecruitTankmanModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.setTankmanModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.setTmanSkillsModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.crew.barracks_view.showJunkTankmenConversion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.barracks_view.showPersonalCase

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.showRecruitWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.crew.barracks_view.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.barracks_view.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

## Relationships

- gui.impl.lobby.crew.barracks_view.BaseTankmanListView - **INHERITS** -> gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BaseTankmanListView._fillRecruits (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BaseTankmanListView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BaseTankmanListView._onLoadCards (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BaseTankmanListView._fillVisibleCards (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.BaseTankmanListView._tankmenProvider (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BaseTankmanListView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BaseTankmanListView._fillRecruitCard (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BaseTankmanListView._onPlayVoiceover (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BaseTankmanListView._fillTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BaseTankmanListView._onTankmenBufferUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BaseTankmanListView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BaseTankmanListView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BaseTankmanListView._fillTankmanCard (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.BaseTankmanListView._recruitsProvider (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BaseTankmanListView._onTankmanRestore (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BaseTankmanListView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.BaseTankmanListView._filterState (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view - **IMPORTS** -> gui.server_events.recruit_helper (Runtime module namespace reference)
- gui.impl.lobby.crew.barracks_view.BunksConfirmDiscountTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.BunksConfirmDiscountTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.BunksConfirmDiscountTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.BunksConfirmDiscountTooltip - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BunksConfirmDiscountTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.CONTEXT_MENU_HANDLER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.barracks_view.FilterState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.FilterState - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.FilterState.searchString (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterState._clear (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterState._reinitState (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterState.clear (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterState.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterState.update (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterState - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.FilterState.state (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterState.GROUPS (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.getTankmanKind (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.setDisableReason (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.setRecruitGlowImage (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.setIconName (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.getRecruitGlowImage (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.TankmanModel.tankmanVehicleInfo (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.setIsInSkin (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.getNation (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.setLocation (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.setRole (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.getSkillsType (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.setNation (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.setHasPostProgression (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.getIsInSkin (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.getTimeToDismiss (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.setIsNew (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.setHasRolePenalty (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.setHasVoiceover (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.getVehicleInfoType (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.setIsMainActionDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.getIsNew (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.getHasRolePenalty (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.getRole (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.setCardState (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.getLastSkillLevel (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.setTimeToDismiss (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.setLastSkillLevel (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.getHasPostProgression (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.getLocation (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.getTankmanID (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.getDisableReason (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.setRecruitID (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.getTankmanVehicleInfoType (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.getFullUserName (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.setDisableIcon (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.setFullUserName (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.setTankmanID (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.getCardState (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.getIconName (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.TankmanModel.skills (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.getRecruitID (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.getIsMainActionDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.getHasVoiceover (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.setTankmanKind (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanModel.getDisableIcon (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmanModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.TankmanModel.vehicleInfo (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.setPlayerVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.specialVoice (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.arenaMusicSetup (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.checkTagForSpecialVoice (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.RecruitsDataProvider - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.RecruitsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.RecruitsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getFilterByNations (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.RecruitsDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.RecruitsDataProvider.newItemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.RecruitsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.RecruitsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getFilterByLocationCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.RecruitsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getConditionSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.RecruitsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.RecruitsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getSearchCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.RecruitsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.RecruitsDataProvider._getFilterByRoles (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksViewModel.setHasUndertrainedCrewMembers (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksViewModel.setTankmanList (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksViewModel.setItemsOffset (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksViewModel.getIsBerthsOnSale (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksViewModel.setIsCleanButtonEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksViewModel.getHasFilters (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksViewModel.getIsBannerVisible (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksViewModel.setIsBannerVisible (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksViewModel.getItemsAmount (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksViewModel.getHasUndertrainedCrewMembers (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksViewModel.getIsCleanButtonEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.BarracksViewModel.berthsAmount (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksViewModel.getTankmanList (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksViewModel.setHasFilters (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksViewModel.getBerthsAmountType (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksViewModel.setItemsAmount (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksViewModel.setIsBerthsOnSale (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksViewModel.getTankmanListType (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksViewModel.getItemsOffset (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BARRACKS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view - **IMPORTS** -> gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.impl.lobby.crew.barracks_view.CrewBannerWidget - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.CrewBannerWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.CrewBannerWidget.LAYOUT_ID (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.CrewBannerWidget - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.CrewBannerWidget.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.CrewBannerWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.CrewBannerWidget.fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.CrewBannerWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.CrewBannerWidget._CrewBannerWidget__onFill (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.CrewBannerWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.CrewBannerWidget._CrewBannerWidget__onReset (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.CrewBannerWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.CrewBannerWidget._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.barracks_view.CompoundDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.CompoundDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.CompoundDataProvider.itemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.CompoundDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.CompoundDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.CompoundDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.CompoundDataProvider.update (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.CompoundDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.CompoundDataProvider.subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.CompoundDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.CompoundDataProvider.unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.CompoundDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.CompoundDataProvider.initialItemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.CompoundDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.CompoundDataProvider._onProviderDataChanged (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.RetireUndertrainedTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.RetireUndertrainedTooltip - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.RetireUndertrainedTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.RetireUndertrainedTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.RetireUndertrainedTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.Persistor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.Persistor - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.Persistor.load (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.Persistor - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.Persistor._Persistor__storableState (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.Persistor - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.Persistor.save (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers._TankmenSortCriteriaMixin (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmenDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByLocationCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmenDataProvider._TankmenDataProvider__applyFilters (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getConditionSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.TankmenDataProvider._locationStateKey (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByVehicleTypeCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmenDataProvider.tankmenInBarracksCount (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByTankmanRoleCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getDismissedTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByVehicleCDCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByVehicleTierCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByNationCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmenDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getInventoryTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getFilterByVehicleGradeCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.TankmenDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmenDataProvider._getSearchCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view - **IMPORTS** -> gui.game_control.restore_contoller (Runtime module namespace reference)
- gui.impl.lobby.crew.barracks_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.IRestoreController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.IRestoreController - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IRestoreController - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IRestoreController - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IRestoreController - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.ICrewController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.ICrewController - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.ICrewController.setWidgetData (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.ICrewController - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.ICrewController.getWidgetData (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.FilterPanelType - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterPanelType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **INHERITS** -> gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onResetFilters (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._onVehicleLockChanged (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.BarracksView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onFilterStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onPlayTankmanVoiceover (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onRetireUndertrained (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onBerthsPricesChanged (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._fillRecruitCard (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onClickBuyBerth (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.BarracksView._recruitsProvider (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__fillCardList (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._updateJunkTankmenBtn (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__initFilterPanelWidget (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.BarracksView._filterState (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._fillVisibleCards (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onTankmanDismiss (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.BarracksView._tankmenProvider (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onTankmenBerthsCountUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onTankmanRecruit (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onNewTankmanHovered (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onJunkTankmanChanged (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onTankmenBufferUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._fillTankmanCard (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onTankmanSelected (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__refreshRecruitsForVisit (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__onNewRecruits (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BarracksView - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BarracksView._BarracksView__showHangar (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.BackportContextMenuWindow._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.impl.lobby.crew.barracks_view.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.Currency - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.Currency - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.Currency - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterPanelWidget.refreshAmountInfo (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.barracks_view.FilterPanelWidget.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterPanelWidget.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__onSearch (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterPanelWidget._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__onPopoverStatusChanged (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterPanelWidget.updateFilterToggleCounter (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__onUpdateFilter (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterPanelWidget.updateHasDiscountAlert (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__onResetFilter (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterPanelWidget.updateAmountInfo (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterPanelWidget._FilterPanelWidget__onPopoverStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterPanelWidget._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterPanelWidget.resetState (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterPanelWidget.LAYOUT_ID (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterPanelWidget.hasAppliedFilters (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterPanelWidget.updatePopoverGroupSettings (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.FilterPanelWidget.applyStateToModel (Runtime class dictionary)
- gui.impl.lobby.crew.barracks_view - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.crew.barracks_view.TankmanKind - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.barracks_view.TankmanKind - **DECLARES_METHOD** -> gui.impl.lobby.crew.barracks_view.TankmanKind._member_type_ (Runtime class dictionary)