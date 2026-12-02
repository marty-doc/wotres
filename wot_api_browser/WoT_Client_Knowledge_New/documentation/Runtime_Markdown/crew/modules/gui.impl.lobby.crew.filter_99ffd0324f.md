# gui.impl.lobby.crew.filter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.lobby.crew.filter
- **Objects:** 66
- **Updated:** 2026-12-02 11:11:27

## Objects

### gui.impl.lobby.crew.filter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/filter/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "DataCardFilter", 
    "FilterGroupSettings", 
    "FilterState", 
    "FilterToggleButtonModel", 
    "FilterToggleGroupModel", 
    "GRADE_ELITE", 
    "GRADE_PREMIUM", 
    "GRADE_PRIMARY", 
    "GUI_NATIONS", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "R", 
    "SEARCH_MAX_LENGTH", 
    "TANKMEN_ROLES_ORDER_DICT", 
    "TankmanKind", 
    "TankmanLocation", 
    "ToggleButtonSettings", 
    "ToggleGroupType", 
    "VEHICLE_GRADES", 
    "VEHICLE_LOCATION_IN_HANGAR", 
    "VEHICLE_TYPES_ORDER", 
    "_createTankmanKindToggle", 
    "_getTankmanLocationToggles", 
    "data_providers", 
    "filter_panel_widget", 
    "getNationSettings", 
    "getPersonalDataCardTypeSettings", 
    "getTankmanKindSettings", 
    "getTankmanLocationSettings", 
    "getTankmanRoleSettings", 
    "getVehicleGradeSettings", 
    "getVehicleLocationSettings", 
    "getVehicleTierSettings", 
    "getVehicleTypeSettings", 
    "state", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.DataCardFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DOCUMENT", 
    "SUITABLESKIN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.DataCardFilter._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.DataCardFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterGroupSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.FilterGroupSettings.pack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterGroupSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.FilterState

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterState.GROUPS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterState._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterState._reinitState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterState.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterState.reinit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterState.searchString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.filter.FilterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.FilterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterState.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID, fieldID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleButtonModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getCounter", 
    "getIcon", 
    "getId", 
    "getIsSelected", 
    "getTooltipType", 
    "setCounter", 
    "setIcon", 
    "setId", 
    "setIsSelected", 
    "tooltip"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleButtonModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleButtonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleButtonModel.getCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleButtonModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleButtonModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleButtonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleButtonModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleButtonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleButtonModel.getIsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleButtonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleButtonModel.getTooltipType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleButtonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleButtonModel.setCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleButtonModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleButtonModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleButtonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleButtonModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleButtonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleButtonModel.setIsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleButtonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleButtonModel.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleButtonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleGroupModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getFilters", 
    "getFiltersType", 
    "getHasDiscount", 
    "getId", 
    "getLabel", 
    "getType", 
    "setFilters", 
    "setHasDiscount", 
    "setId", 
    "setLabel", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleGroupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleGroupModel.getFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleGroupModel.getFiltersType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleGroupModel.getHasDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleGroupModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleGroupModel.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleGroupModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleGroupModel.setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleGroupModel.setHasDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleGroupModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleGroupModel.setLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.FilterToggleGroupModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.FilterToggleGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.GRADE_ELITE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

elite

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.GRADE_PREMIUM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

premium

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.crew.filter.GRADE_PRIMARY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

primary

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.MAX_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.MIN_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.filter.SEARCH_MAX_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.TankmanKind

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.TankmanKind._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.TankmanKind"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.TankmanLocation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DISMISSED", 
    "INBARRACKS", 
    "INTANK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.TankmanLocation._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.TankmanLocation"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.ToggleButtonSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.ToggleButtonSettings.pack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.ToggleButtonSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.ToggleGroupType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "DEFAULT", 
    "LOCATION", 
    "NATION", 
    "PERSONALDATATYPE", 
    "TANKMANKIND", 
    "TANKMANROLE", 
    "VEHICLECD", 
    "VEHICLEGRADE", 
    "VEHICLETIER", 
    "VEHICLETYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.ToggleGroupType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.ToggleGroupType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.VEHICLE_LOCATION_IN_HANGAR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

in_hangar

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.crew.filter._createTankmanKindToggle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankmanKind)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter._getTankmanLocationToggles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.getNationSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (customTooltipBody=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.getPersonalDataCardTypeSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.getTankmanKindSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (labelResId=0, options=, dismissedTooltipTargetId=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.filter.getTankmanLocationSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (withTankmanKind=True, labelResId=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.filter.getTankmanRoleSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (hasDiscount=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.filter.getVehicleGradeSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (options=, withLocation=False, labelResId=77297, tooltipDynAccessor=ResAccessor(resId=77332, path=R.strings.crew.filter.tooltip.vehicleGrade))

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.filter.getVehicleLocationSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.filter.getVehicleTierSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (labelResId=77294)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.filter.getVehicleTypeSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (labelResId=77290, customTooltipBody=77329)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

## Relationships

- gui.impl.lobby.crew.filter - **IMPORTS** -> gui.impl.lobby.crew.filter.data_providers (Runtime module namespace reference)
- gui.impl.lobby.crew.filter.FilterState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.FilterState - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.FilterState.searchString (Runtime property descriptor)
- gui.impl.lobby.crew.filter.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterState._clear (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterState._reinitState (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterState.clear (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterState.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterState.update (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterState - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.FilterState.state (Runtime property descriptor)
- gui.impl.lobby.crew.filter.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterState.GROUPS (Runtime class dictionary)
- gui.impl.lobby.crew.filter - **IMPORTS** -> gui.impl.lobby.crew.filter.filter_panel_widget (Runtime module namespace reference)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterToggleGroupModel.getFiltersType (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterToggleGroupModel.getFilters (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterToggleGroupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterToggleGroupModel.getType (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterToggleGroupModel.setLabel (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterToggleGroupModel.getId (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterToggleGroupModel.setHasDiscount (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterToggleGroupModel.setFilters (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterToggleGroupModel.getLabel (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterToggleGroupModel.setId (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterToggleGroupModel.getHasDiscount (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleGroupModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterToggleGroupModel.setType (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterToggleButtonModel.setCounter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterToggleButtonModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterToggleButtonModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterToggleButtonModel.getId (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterToggleButtonModel.getIsSelected (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.FilterToggleButtonModel.tooltip (Runtime property descriptor)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterToggleButtonModel.setIsSelected (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterToggleButtonModel.getCounter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterToggleButtonModel.getTooltipType (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterToggleButtonModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterToggleButtonModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterToggleButtonModel.setId (Runtime class dictionary)
- gui.impl.lobby.crew.filter.DataCardFilter - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.filter.DataCardFilter - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.DataCardFilter._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.filter.TankmanKind - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.filter.TankmanKind - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.TankmanKind._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.filter.TankmanLocation - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.filter.TankmanLocation - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.TankmanLocation._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.filter.FilterGroupSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.FilterGroupSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.FilterGroupSettings.pack (Runtime class dictionary)
- gui.impl.lobby.crew.filter.ToggleGroupType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.filter.ToggleGroupType - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.ToggleGroupType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.filter - **IMPORTS** -> gui.impl.lobby.crew.filter.state (Runtime module namespace reference)
- gui.impl.lobby.crew.filter.ToggleButtonSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.ToggleButtonSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.ToggleButtonSettings.pack (Runtime class dictionary)
- gui.impl.lobby.crew.filter - **IMPORTS** -> typing (Runtime module namespace reference)