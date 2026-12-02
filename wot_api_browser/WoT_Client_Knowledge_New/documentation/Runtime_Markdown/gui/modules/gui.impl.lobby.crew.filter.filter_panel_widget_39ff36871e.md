# gui.impl.lobby.crew.filter.filter_panel_widget

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crew.filter.filter_panel_widget
- **Objects:** 104
- **Updated:** 2026-12-02 11:11:28

## Objects

### gui.impl.lobby.crew.filter.filter_panel_widget

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/filter/filter_panel_widget.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "Event", 
    "FilterPanelType", 
    "FilterPanelWidget", 
    "FilterPanelWidgetModel", 
    "FilterPopoverView", 
    "FilterState", 
    "PopOverWindow", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "ViewStatus", 
    "WindowLayer", 
    "args2params", 
    "typing"
  ]
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelType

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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelType"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget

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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.LAYOUT_ID

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget"
}

**Additional Topics:** XML and Game Configuration

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__fillModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__onPopoverStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__onPopoverStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__onResetFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__onSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__onUpdateFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.applyStateToModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.hasAppliedFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.refreshAmountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.resetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.updateAmountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filteredAmount, totalAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.updateFilterToggleCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterId, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.updateHasDiscountAlert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasDiscountAlert)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.updatePopoverGroupSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, popoverGroupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "_initialize", 
    "amountInfo", 
    "filter", 
    "getAmountInfoType", 
    "getFilterType", 
    "getHasAppliedFilters", 
    "getHasDiscountAlert", 
    "getIsPopoverEnabled", 
    "getIsPopoverHighlighted", 
    "getIsSearchEnabled", 
    "getPanelType", 
    "getPopoverTooltipBody", 
    "getPopoverTooltipHeader", 
    "getSearchPlaceholder", 
    "getSearchString", 
    "getSearchTooltipBody", 
    "getSearchTooltipHeader", 
    "getTitle", 
    "onResetFilter", 
    "onSearch", 
    "onUpdateFilter", 
    "setHasAppliedFilters", 
    "setHasDiscountAlert", 
    "setIsPopoverEnabled", 
    "setIsPopoverHighlighted", 
    "setIsSearchEnabled", 
    "setPanelType", 
    "setPopoverTooltipBody", 
    "setPopoverTooltipHeader", 
    "setSearchPlaceholder", 
    "setSearchString", 
    "setSearchTooltipBody", 
    "setSearchTooltipHeader", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.amountInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getAmountInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getHasAppliedFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getHasDiscountAlert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getIsPopoverEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getIsPopoverHighlighted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getIsSearchEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getPopoverTooltipBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getPopoverTooltipHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getSearchPlaceholder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getSearchString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getSearchTooltipBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getSearchTooltipHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setHasAppliedFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setHasDiscountAlert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setIsPopoverEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setIsPopoverHighlighted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setIsSearchEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setPopoverTooltipBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setPopoverTooltipHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setSearchPlaceholder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setSearchString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setSearchTooltipBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setSearchTooltipHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_FilterPopoverView__canResetCallback", 
    "_FilterPopoverView__fillModel", 
    "_FilterPopoverView__groupSettings", 
    "_FilterPopoverView__onResetFilter", 
    "_FilterPopoverView__onStateUpdated", 
    "_FilterPopoverView__onUpdateFilter", 
    "_FilterPopoverView__showResetBtn", 
    "_FilterPopoverView__state", 
    "_FilterPopoverView__title", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "itemsCache", 
    "onTooltipCreated", 
    "updateGroupSettings", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView._FilterPopoverView__fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView._FilterPopoverView__onResetFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView._FilterPopoverView__onUpdateFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView.updateGroupSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterState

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

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterState.GROUPS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterState"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterState._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterState"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterState._reinitState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterState"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterState.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterState"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterState.reinit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterState"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterState.searchString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterState"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterState"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.FilterState.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID, fieldID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.FilterState"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.PopOverWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "popOverModel"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.crew.filter.filter_panel_widget.PopOverWindow.popOverModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.PopOverWindow"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.R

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

**Additional Topics:** XML and Game Configuration

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewFlags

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

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewFlags"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl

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

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings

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

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings"
}

### gui.impl.lobby.crew.filter.filter_panel_widget.ViewStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.filter.filter_panel_widget.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.filter.filter_panel_widget.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.impl.lobby.crew.filter.filter_panel_widget.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView - **INHERITS** -> gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView.updateGroupSettings (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView._FilterPopoverView__onUpdateFilter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView._FilterPopoverView__fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPopoverView._FilterPopoverView__onResetFilter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.PopOverWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.PopOverWindow - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.filter_panel_widget.PopOverWindow.popOverModel (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.refreshAmountInfo (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__onSearch (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__onPopoverStatusChanged (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.updateFilterToggleCounter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__onUpdateFilter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.updateHasDiscountAlert (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__onResetFilter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.updateAmountInfo (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._FilterPanelWidget__onPopoverStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.resetState (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.LAYOUT_ID (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.hasAppliedFilters (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.updatePopoverGroupSettings (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidget.applyStateToModel (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setSearchString (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getIsPopoverHighlighted (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getHasAppliedFilters (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setIsPopoverHighlighted (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setHasAppliedFilters (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getSearchTooltipBody (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.amountInfo (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setSearchTooltipBody (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getIsPopoverEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getHasDiscountAlert (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setPopoverTooltipHeader (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setPopoverTooltipBody (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getAmountInfoType (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getPanelType (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getSearchPlaceholder (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getSearchString (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getPopoverTooltipBody (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getSearchTooltipHeader (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getPopoverTooltipHeader (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setSearchPlaceholder (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setIsPopoverEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setHasDiscountAlert (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.filter (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.getIsSearchEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setIsSearchEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setPanelType (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelWidgetModel.setSearchTooltipHeader (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterState - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterState.searchString (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterState._clear (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterState._reinitState (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterState.clear (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterState.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterState.update (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterState - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterState.state (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterState.GROUPS (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.filter_panel_widget.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelType - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.filter_panel_widget.FilterPanelType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.filter.filter_panel_widget - **IMPORTS** -> Event (Runtime module namespace reference)