# gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view
- **Objects:** 18
- **Updated:** 2026-12-02 11:14:01

## Objects

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/veh_post_progression/tooltips/setup_tooltip_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BaseFeatureTooltipView", 
    "R", 
    "SetupFeatureType", 
    "SetupTooltipView", 
    "SetupTooltipViewModel", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.BaseFeatureTooltipView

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

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.BaseFeatureTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, step, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.BaseFeatureTooltipView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.BaseFeatureTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.BaseFeatureTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.R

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

**Additional Topics:** User Interface, XML and Game Configuration, Progression and Economy, Resources and Configuration

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupFeatureType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "OPTDEVBOOSTERSSWITCH", 
    "SHELLSCONSUMABLESSWITCH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupFeatureType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupFeatureType"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipView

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
    "gui.impl.lobby.veh_post_progression.tooltips.base_feature_tooltip_view.BaseFeatureTooltipView"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, step, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIconName", 
    "getIsLevelShown", 
    "getType", 
    "setIconName", 
    "setIsLevelShown", 
    "setType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.post_progression.tooltip.feature_tooltip_view_model.FeatureTooltipViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.getIsLevelShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.setIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.setIsLevelShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

## Relationships

- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipView - **INHERITS** -> gui.impl.lobby.veh_post_progression.tooltips.base_feature_tooltip_view.BaseFeatureTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.BaseFeatureTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.BaseFeatureTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.BaseFeatureTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.BaseFeatureTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.BaseFeatureTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupFeatureType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupFeatureType - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupFeatureType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.post_progression.tooltip.feature_tooltip_view_model.FeatureTooltipViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.setIsLevelShown (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.setIconName (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.getType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.getIsLevelShown (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.getIconName (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.setup_tooltip_view.SetupTooltipViewModel.setType (Runtime class dictionary)