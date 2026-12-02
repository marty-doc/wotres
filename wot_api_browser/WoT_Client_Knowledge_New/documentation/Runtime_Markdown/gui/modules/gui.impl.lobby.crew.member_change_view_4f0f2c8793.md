# gui.impl.lobby.crew.member_change_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crew.member_change_view
- **Objects:** 233
- **Updated:** 2026-12-02 11:11:30

## Objects

### gui.impl.lobby.crew.member_change_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/member_change_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "BaseCrewView", 
    "BaseTankmanListView", 
    "CACHE_SYNC_REASON", 
    "CompoundDataProvider", 
    "FilterPanelType", 
    "FilterPanelWidget", 
    "FilterState", 
    "IItemsCache", 
    "IRestoreController", 
    "IShopRequester", 
    "ISpecialSoundCtrl", 
    "LOCK_REASON", 
    "MemberChangeTankmanModel", 
    "MemberChangeView", 
    "MemberChangeViewModel", 
    "NO_SLOT", 
    "NO_VEHICLE_ID", 
    "Persistor", 
    "R", 
    "RecruitsChangeDataProvider", 
    "TankmanCardState", 
    "TankmanKind", 
    "TankmenChangeDataProvider", 
    "VehicleSkillPreviewParamsPresenter", 
    "ViewFlags", 
    "ViewSettings", 
    "args2params", 
    "dependency", 
    "dialogs", 
    "discountPercent", 
    "factory", 
    "fillVehicleInfo", 
    "g_playerEvents", 
    "getTankmanKindSettings", 
    "getTankmanLocationSettings", 
    "getTankmanRoleSettings", 
    "getVehicleTierSettings", 
    "getVehicleTypeSettings", 
    "restore_contoller", 
    "setRecruitTankmanModel", 
    "setTankmanModel", 
    "setTmanSkillsModel", 
    "showRecruitWindow"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.BaseCrewView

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
    "_fillViewModel", 
    "_onLoading", 
    "_setBackButtonLabel", 
    "_updateViewModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.BaseCrewView._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseCrewView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.BaseCrewView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseCrewView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.BaseCrewView._setBackButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseCrewView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.BaseCrewView._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseCrewView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView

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

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._fillRecruitCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList, recruitInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._fillRecruits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList, limit, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._fillTankmanCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._fillTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList, limit, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._fillVisibleCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._filterState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._onLoadCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._onPlayVoiceover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, recruitID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._onTankmanRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._onTankmenBufferUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._recruitsProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView._tankmenProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.BaseTankmanListView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.BaseTankmanListView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.CompoundDataProvider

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

### gui.impl.lobby.crew.member_change_view.CompoundDataProvider._onProviderDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.CompoundDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.CompoundDataProvider.initialItemsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.CompoundDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.CompoundDataProvider.itemsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.CompoundDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.CompoundDataProvider.reinit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.CompoundDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.CompoundDataProvider.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.CompoundDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.member_change_view.CompoundDataProvider.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.CompoundDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.member_change_view.CompoundDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.CompoundDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.FilterPanelType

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

### gui.impl.lobby.crew.member_change_view.FilterPanelType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelType"
}

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget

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

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget.LAYOUT_ID

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__fillModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__onPopoverStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__onPopoverStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__onResetFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__onSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__onUpdateFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget.applyStateToModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget.hasAppliedFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget.refreshAmountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget.resetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget.updateAmountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filteredAmount, totalAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget.updateFilterToggleCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterId, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget.updateHasDiscountAlert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasDiscountAlert)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget.updatePopoverGroupSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, popoverGroupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.member_change_view.FilterPanelWidget.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.member_change_view.FilterState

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

### gui.impl.lobby.crew.member_change_view.FilterState.GROUPS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.FilterState._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.FilterState._reinitState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.FilterState.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.FilterState.reinit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.FilterState.searchString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.FilterState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.FilterState.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID, fieldID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.IItemsCache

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

### gui.impl.lobby.crew.member_change_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.IRestoreController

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

### gui.impl.lobby.crew.member_change_view.IRestoreController.getDismissedTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IRestoreController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.crew.member_change_view.IRestoreController.getMaxTankmenBufferLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IRestoreController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.crew.member_change_view.IRestoreController.getTankmenBeingDeleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IRestoreController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.crew.member_change_view.IRestoreController.getTankmenDeletedBySelling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IRestoreController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.crew.member_change_view.IShopRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "bestGoody", 
    "customRoleSlotChangeCost", 
    "defaults", 
    "getNotInShopProgressionLvlItems", 
    "getPersonalVehicleDiscountPrice", 
    "getPetCostWithDiscount", 
    "getPremiumCostWithDiscount", 
    "getTankmanCostItemPrices", 
    "getTankmanCostWithGoodyDiscount", 
    "getVehicleDiscountDescriptions", 
    "getVehicleSlotsItemPrice", 
    "isActionOnPremium", 
    "personalPremiumPacketsDiscounts", 
    "personalSlotDiscounts", 
    "personalTankmanDiscounts", 
    "personalVehicleDiscounts"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IShopCommonStats", 
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.crew.member_change_view.IShopRequester.bestGoody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodies)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.crew.member_change_view.IShopRequester.customRoleSlotChangeCost

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.crew.member_change_view.IShopRequester.getNotInShopProgressionLvlItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.crew.member_change_view.IShopRequester.getPersonalVehicleDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.crew.member_change_view.IShopRequester.getPetCostWithDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petPrice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.crew.member_change_view.IShopRequester.getPremiumCostWithDiscount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.IShopRequester.getTankmanCostItemPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.crew.member_change_view.IShopRequester.getTankmanCostWithGoodyDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.crew.member_change_view.IShopRequester.getVehicleDiscountDescriptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.crew.member_change_view.IShopRequester.getVehicleSlotsItemPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSlotsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.crew.member_change_view.IShopRequester.isActionOnPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.IShopRequester.personalPremiumPacketsDiscounts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.IShopRequester.personalSlotDiscounts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.crew.member_change_view.IShopRequester.personalTankmanDiscounts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.crew.member_change_view.IShopRequester.personalVehicleDiscounts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.IShopRequester"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl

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

### gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.arenaMusicSetup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.checkTagForSpecialVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.specialVoice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.LOCK_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ANY_MASK", 
    "BREAKER", 
    "IN_QUEUE", 
    "NONE", 
    "ON_ARENA", 
    "PREBATTLE", 
    "UNIT"
  ], 
  "bases": []
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIsInSameVehicle", 
    "setIsInSameVehicle"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.tankman_model.TankmanModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel.getIsInSameVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel.setIsInSameVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView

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

### gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__changeRoleAndEquipConfirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newTankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__createTankmanModelByTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__equipTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newTankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__getPopoverGroupSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__isChangeRoleDiscountAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__roleChangeDiscountPercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__updateTankmanData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__updatedRoleChangeCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView._createDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView._fillRecruitCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList, recruitInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView._fillTankmanCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.MemberChangeView._fillTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList, limit, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.MemberChangeView._fillTankmenList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.MemberChangeView._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView._fillVisibleCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView._filterState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.member_change_view.MemberChangeView._getDefaultFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onChangeSlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onClose

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onCrewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onEmptySlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onFilterStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onItemsCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onPlayRecruitVoiceover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onRecruitNewTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onRecruitSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onResetFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onTankmanRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onTankmanSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onVehicleLockChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, lockReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.MemberChangeView._onWidgetChangeCrewClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, slotIdx, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._recruitsProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView._setWidgets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

### gui.impl.lobby.crew.member_change_view.MemberChangeView._tankmenProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.MemberChangeView.selectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeView.widgetAutoSelectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeView"
}

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_initialize", 
    "getHasCrew", 
    "getHasFilters", 
    "getIsRecruitDisabled", 
    "getItemsAmount", 
    "getItemsOffset", 
    "getNation", 
    "getRequiredRole", 
    "getRoleChangeDiscountPercent", 
    "getTankmanList", 
    "getTankmanListType", 
    "getVehicle", 
    "getVehicleInfoType", 
    "onLoadCards", 
    "onPlayRecruitVoiceover", 
    "onRecruitNewTankman", 
    "onRecruitSelected", 
    "onResetFilters", 
    "onTankmanRestore", 
    "onTankmanSelected", 
    "setHasCrew", 
    "setHasFilters", 
    "setIsRecruitDisabled", 
    "setItemsAmount", 
    "setItemsOffset", 
    "setNation", 
    "setRequiredRole", 
    "setRoleChangeDiscountPercent", 
    "setTankmanList", 
    "setVehicle", 
    "vehicleInfo"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.common.base_crew_view_model.BaseCrewViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getHasCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getHasFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getIsRecruitDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getItemsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getItemsOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getRequiredRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getRoleChangeDiscountPercent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getTankmanList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getTankmanListType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getVehicleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setHasCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setHasFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setIsRecruitDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setItemsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setItemsOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setRequiredRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setRoleChangeDiscountPercent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setTankmanList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.vehicleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.MemberChangeViewModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.NO_SLOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.NO_VEHICLE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.Persistor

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

### gui.impl.lobby.crew.member_change_view.Persistor._Persistor__storableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.Persistor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.Persistor.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.Persistor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.Persistor.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.Persistor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.R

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

### gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_RecruitsChangeDataProvider__role", 
    "_RecruitsChangeDataProvider__tankman", 
    "_RecruitsChangeDataProvider__vehicle", 
    "_getInitialFilterCriteria", 
    "_getSortKeyCriteria", 
    "_getWrapper", 
    "_itemsGetter", 
    "reinit", 
    "role", 
    "tankman", 
    "vehicle"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin", 
    "gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider._getInitialFilterCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider._getSortKeyCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider._getWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider._itemsGetter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider.reinit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider.tankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.TankmanCardState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT", 
    "DISABLED", 
    "SELECTED", 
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

### gui.impl.lobby.crew.member_change_view.TankmanCardState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmanCardState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.TankmanKind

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

### gui.impl.lobby.crew.member_change_view.TankmanKind._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmanKind"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_TankmenChangeDataProvider__reorderRoles", 
    "_TankmenChangeDataProvider__role", 
    "_TankmenChangeDataProvider__rolesOrder", 
    "_TankmenChangeDataProvider__tankman", 
    "_TankmenChangeDataProvider__vehicle", 
    "_getFilterByLocationCriteria", 
    "_getFiltersList", 
    "_getInitialFilterCriteria", 
    "_getInitialItems", 
    "_getSortKeyCriteria", 
    "_getWrapper", 
    "_itemsGetter", 
    "_locationStateKey", 
    "reinit", 
    "role", 
    "tankman", 
    "vehicle"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin", 
    "gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._TankmenChangeDataProvider__reorderRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requiredRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getFilterByLocationCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getFiltersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getInitialFilterCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getInitialItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getSortKeyCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._itemsGetter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._locationStateKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider.reinit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider.tankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getComparator", 
    "_isAdditionalValueEnabled", 
    "_isExtraParamEnabled", 
    "updateForSkill"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter._getComparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter._isAdditionalValueEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter._isExtraParamEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter.updateForSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.ViewFlags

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

### gui.impl.lobby.crew.member_change_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.ViewFlags"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.ViewSettings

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

### gui.impl.lobby.crew.member_change_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.member_change_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.member_change_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.member_change_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.member_change_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.member_change_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.member_change_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.member_change_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.member_change_view.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.discountPercent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, defaultValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.fillVehicleInfo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.g_playerEvents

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

### gui.impl.lobby.crew.member_change_view.getTankmanKindSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (labelResId=0, options=, dismissedTooltipTargetId=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.member_change_view.getTankmanLocationSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (withTankmanKind=True, labelResId=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.member_change_view.getTankmanRoleSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (hasDiscount=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.member_change_view.getVehicleTierSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (labelResId=77294)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.member_change_view.getVehicleTypeSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (labelResId=77290, customTooltipBody=77329)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.member_change_view.setRecruitTankmanModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.setTankmanModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.member_change_view.setTmanSkillsModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crew.member_change_view.showRecruitWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.impl.lobby.crew.member_change_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.TankmanCardState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.TankmanCardState - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.TankmanCardState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView - **INHERITS** -> gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.BaseTankmanListView._fillRecruits (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.BaseTankmanListView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.BaseTankmanListView._onLoadCards (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.BaseTankmanListView._fillVisibleCards (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.BaseTankmanListView._tankmenProvider (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.BaseTankmanListView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.BaseTankmanListView._fillRecruitCard (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.BaseTankmanListView._onPlayVoiceover (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.BaseTankmanListView._fillTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.BaseTankmanListView._onTankmenBufferUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.BaseTankmanListView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.BaseTankmanListView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.BaseTankmanListView._fillTankmanCard (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.BaseTankmanListView._recruitsProvider (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.BaseTankmanListView._onTankmanRestore (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseTankmanListView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.BaseTankmanListView._filterState (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.crew.common.base_crew_view_model.BaseCrewViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getVehicleInfoType (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getHasCrew (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getRoleChangeDiscountPercent (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setTankmanList (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setItemsOffset (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getHasFilters (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getNation (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setIsRecruitDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getRequiredRole (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getItemsAmount (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setNation (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setRequiredRole (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setHasCrew (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getIsRecruitDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getTankmanListType (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getTankmanList (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setHasFilters (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setItemsAmount (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.getItemsOffset (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.setRoleChangeDiscountPercent (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.MemberChangeViewModel.vehicleInfo (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.IRestoreController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.IRestoreController - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IRestoreController - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IRestoreController - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IRestoreController - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.crew.tankman_model.TankmanModel (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel.setIsInSameVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel.getIsInSameVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeTankmanModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseCrewView - **INHERITS** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.BaseCrewView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.BaseCrewView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseCrewView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.BaseCrewView._setBackButtonLabel (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseCrewView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.BaseCrewView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.BaseCrewView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.BaseCrewView._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.crew.member_change_view.FilterPanelType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.FilterPanelType - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterPanelType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers.RecruitsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider.role (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider._getWrapper (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.RecruitsChangeDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.FilterState - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.FilterState.searchString (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterState._clear (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterState._reinitState (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterState.clear (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterState.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterState.update (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterState - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.FilterState.state (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterState.GROUPS (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.IShopRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IShopCommonStats (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.IShopRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.IShopRequester - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.IShopRequester.isActionOnPremium (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IShopRequester - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.IShopRequester.bestGoody (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IShopRequester - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.IShopRequester.personalSlotDiscounts (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.IShopRequester - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.IShopRequester.personalTankmanDiscounts (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.IShopRequester - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.IShopRequester.getNotInShopProgressionLvlItems (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IShopRequester - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.IShopRequester.getTankmanCostWithGoodyDiscount (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IShopRequester - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.IShopRequester.getVehicleSlotsItemPrice (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IShopRequester - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.IShopRequester.getPetCostWithDiscount (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IShopRequester - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.IShopRequester.getVehicleDiscountDescriptions (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IShopRequester - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.IShopRequester.customRoleSlotChangeCost (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IShopRequester - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.IShopRequester.personalPremiumPacketsDiscounts (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.IShopRequester - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.IShopRequester.getPremiumCostWithDiscount (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IShopRequester - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.IShopRequester.getPersonalVehicleDiscountPrice (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IShopRequester - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.IShopRequester.personalVehicleDiscounts (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.IShopRequester - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.IShopRequester.getTankmanCostItemPrices (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.setPlayerVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.specialVoice (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.arenaMusicSetup (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.checkTagForSpecialVoice (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter - **INHERITS** -> gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter._getComparator (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter._isAdditionalValueEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter.updateForSkill (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.VehicleSkillPreviewParamsPresenter._isExtraParamEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view - **IMPORTS** -> gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.impl.lobby.crew.member_change_view.Persistor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.Persistor - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.Persistor.load (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.Persistor - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.Persistor._Persistor__storableState (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.Persistor - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.Persistor.save (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.CompoundDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.CompoundDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.CompoundDataProvider.itemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.CompoundDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.CompoundDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.CompoundDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.CompoundDataProvider.update (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.CompoundDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.CompoundDataProvider.subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.CompoundDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.CompoundDataProvider.unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.CompoundDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.CompoundDataProvider.initialItemsCount (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.CompoundDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.CompoundDataProvider._onProviderDataChanged (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers._BonusSkillsMixin (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers.TankmenDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getFilterByLocationCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._locationStateKey (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getWrapper (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._getInitialItems (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider._TankmenChangeDataProvider__reorderRoles (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider.role (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.TankmenChangeDataProvider.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view - **IMPORTS** -> gui.game_control.restore_contoller (Runtime module namespace reference)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterPanelWidget.refreshAmountInfo (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.FilterPanelWidget.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterPanelWidget.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__onSearch (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterPanelWidget._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__onPopoverStatusChanged (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterPanelWidget.updateFilterToggleCounter (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__onUpdateFilter (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterPanelWidget.updateHasDiscountAlert (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__onResetFilter (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterPanelWidget.updateAmountInfo (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterPanelWidget._FilterPanelWidget__onPopoverStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterPanelWidget._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterPanelWidget.resetState (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterPanelWidget.LAYOUT_ID (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterPanelWidget.hasAppliedFilters (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterPanelWidget.updatePopoverGroupSettings (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.FilterPanelWidget.applyStateToModel (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **INHERITS** -> gui.impl.lobby.crew.base_crew_view.BaseCrewView (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **INHERITS** -> gui.impl.lobby.crew.base_tankman_list_view.BaseTankmanListView (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._setWidgets (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._fillTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._onPlayRecruitVoiceover (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._fillVisibleCards (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.MemberChangeView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._onItemsCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._createDataProvider (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView.widgetAutoSelectSlot (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._onClose (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._recruitsProvider (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._onEmptySlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._onWidgetChangeCrewClick (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._onChangeSlotIdx (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._filterState (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._onVehicleLockChanged (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__equipTankman (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._fillTankmenList (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._tankmenProvider (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._fillRecruitCard (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._onTankmanSelected (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__createTankmanModelByTankman (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._onRecruitSelected (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._onRecruitNewTankman (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__roleChangeDiscountPercent (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._getDefaultFilters (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._onResetFilters (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__changeRoleAndEquipConfirm (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._onDataChanged (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._onCrewChanged (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__isChangeRoleDiscountAvailable (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__updateTankmanData (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__updatedRoleChangeCost (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._MemberChangeView__getPopoverGroupSettings (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._fillTankmanCard (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._onFilterStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView._onTankmanRestore (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.MemberChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.MemberChangeView.selectSlot (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.member_change_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.member_change_view.TankmanKind - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.member_change_view.TankmanKind - **DECLARES_METHOD** -> gui.impl.lobby.crew.member_change_view.TankmanKind._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.member_change_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)