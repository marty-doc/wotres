# gui.impl.auxiliary.selected_filters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.auxiliary.selected_filters
- **Objects:** 53
- **Updated:** 2026-12-02 11:06:03

## Objects

### gui.impl.auxiliary.selected_filters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/auxiliary/selected_filters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseSelectedFilters", 
    "FiltersModel", 
    "OrderedDict", 
    "SubFilterModel", 
    "_FilterData", 
    "absolute_import", 
    "getFilterDecorator", 
    "namedtuple", 
    "operator"
  ]
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_BaseSelectedFilters__filters", 
    "_addFilter", 
    "_clearFilters", 
    "_createSubFilterModel", 
    "_delFilter", 
    "_getFilteredItems", 
    "_selectedFilters", 
    "changeFilter", 
    "checkItem", 
    "clear", 
    "getItems", 
    "initFilters", 
    "resetFilters"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters._addFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters._clearFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters._createSubFilterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters._delFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters._getFilteredItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters.changeFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterName, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters.checkItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters.initFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.BaseSelectedFilters.resetFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.FiltersModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getFilters", 
    "getFiltersType", 
    "getIsEnabled", 
    "getSelectedFilterCount", 
    "getTotalFilterCount", 
    "onFilterChanged", 
    "onFilterReset", 
    "setFilters", 
    "setIsEnabled", 
    "setSelectedFilterCount", 
    "setTotalFilterCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.selected_filters.FiltersModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.selected_filters.FiltersModel.getFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.selected_filters.FiltersModel.getFiltersType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.selected_filters.FiltersModel.getIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.selected_filters.FiltersModel.getSelectedFilterCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.selected_filters.FiltersModel.getTotalFilterCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.selected_filters.FiltersModel.setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.selected_filters.FiltersModel.setIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.selected_filters.FiltersModel.setSelectedFilterCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.selected_filters.FiltersModel.setTotalFilterCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.FiltersModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.selected_filters.OrderedDict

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

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.OrderedDict"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.SubFilterModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIsSelected", 
    "getName", 
    "setIsSelected", 
    "setName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.selected_filters.SubFilterModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.SubFilterModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.selected_filters.SubFilterModel.getIsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.SubFilterModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.selected_filters.SubFilterModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.SubFilterModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.selected_filters.SubFilterModel.setIsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.SubFilterModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.selected_filters.SubFilterModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters.SubFilterModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.auxiliary.selected_filters._FilterData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_FilterData(method, operator)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "method", 
    "operator"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters._FilterData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters._FilterData"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters._FilterData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _FilterData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters._FilterData"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters._FilterData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _FilterData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.selected_filters._FilterData"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters._FilterData.method

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.selected_filters._FilterData"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters._FilterData.operator

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.selected_filters._FilterData"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.selected_filters.getFilterDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (selectedFitler, model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Python API and Object Model

### gui.impl.auxiliary.selected_filters.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.auxiliary.selected_filters.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.auxiliary.selected_filters.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.auxiliary.selected_filters.OrderedDict - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.OrderedDict.keys (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.OrderedDict.update (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.OrderedDict.pop (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.OrderedDict.copy (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.OrderedDict.items (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.OrderedDict.clear (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.OrderedDict.values (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.OrderedDict - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.BaseSelectedFilters - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.selected_filters.BaseSelectedFilters - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.BaseSelectedFilters.changeFilter (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.BaseSelectedFilters - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.BaseSelectedFilters.checkItem (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.BaseSelectedFilters - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.BaseSelectedFilters.resetFilters (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.BaseSelectedFilters - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.BaseSelectedFilters.getItems (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.BaseSelectedFilters - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.BaseSelectedFilters._clearFilters (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.BaseSelectedFilters - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.BaseSelectedFilters._getFilteredItems (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.BaseSelectedFilters - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.BaseSelectedFilters._addFilter (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.BaseSelectedFilters - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.BaseSelectedFilters.initFilters (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.BaseSelectedFilters - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.BaseSelectedFilters._delFilter (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.BaseSelectedFilters - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.BaseSelectedFilters._createSubFilterModel (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.BaseSelectedFilters - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.BaseSelectedFilters.clear (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters._FilterData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.auxiliary.selected_filters._FilterData - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters._FilterData._make (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters._FilterData - **DECLARES_PROPERTY** -> gui.impl.auxiliary.selected_filters._FilterData.method (Runtime property descriptor)
- gui.impl.auxiliary.selected_filters._FilterData - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters._FilterData._replace (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters._FilterData - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters._FilterData._asdict (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters._FilterData - **DECLARES_PROPERTY** -> gui.impl.auxiliary.selected_filters._FilterData.operator (Runtime property descriptor)
- gui.impl.auxiliary.selected_filters - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.impl.auxiliary.selected_filters.FiltersModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.auxiliary.selected_filters.FiltersModel - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.FiltersModel.getFiltersType (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.FiltersModel - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.FiltersModel.getFilters (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.FiltersModel - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.FiltersModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.FiltersModel - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.FiltersModel.getIsEnabled (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.FiltersModel - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.FiltersModel.getSelectedFilterCount (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.FiltersModel - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.FiltersModel.setIsEnabled (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.FiltersModel - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.FiltersModel.getTotalFilterCount (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.FiltersModel - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.FiltersModel.setSelectedFilterCount (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.FiltersModel - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.FiltersModel.setTotalFilterCount (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.FiltersModel - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.FiltersModel.setFilters (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.SubFilterModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.auxiliary.selected_filters.SubFilterModel - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.SubFilterModel.setName (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.SubFilterModel - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.SubFilterModel.getName (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.SubFilterModel - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.SubFilterModel.getIsSelected (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.SubFilterModel - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.SubFilterModel.setIsSelected (Runtime class dictionary)
- gui.impl.auxiliary.selected_filters.SubFilterModel - **DECLARES_METHOD** -> gui.impl.auxiliary.selected_filters.SubFilterModel._initialize (Runtime class dictionary)