# gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view
- **Objects:** 66
- **Updated:** 2026-12-02 11:14:01

## Objects

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/veh_post_progression/tooltips/level_tooltip_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BaseProgressionLevelTooltipView", 
    "BonusModel", 
    "BonusValueModel", 
    "CfgProgressionLevelTooltipView", 
    "CmpProgressionLevelTooltipView", 
    "ModificationType", 
    "PostProgressionLevelTooltipViewModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_BaseProgressionLevelTooltipView__fillModifiers", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsUnlocked", 
    "_getModificationType", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView._BaseProgressionLevelTooltipView__fillModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, modifiers, modification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView._getIsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, step)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView._getModificationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgression, step)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, stepID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getLocaleName", 
    "getValues", 
    "getValuesType", 
    "setLocaleName", 
    "setValues"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel.getLocaleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel.getValuesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel.setLocaleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel.setValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "MUL_VALUE", 
    "_initialize", 
    "getIsDebuff", 
    "getValue", 
    "getValueKey", 
    "getValueType", 
    "setIsDebuff", 
    "setValue", 
    "setValueKey", 
    "setValueType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.getIsDebuff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.getValueKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.getValueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.setIsDebuff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.setValueKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.setValueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CfgProgressionLevelTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsUnlocked", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CmpProgressionLevelTooltipView"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CfgProgressionLevelTooltipView._getIsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, step)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CfgProgressionLevelTooltipView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CfgProgressionLevelTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CfgProgressionLevelTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CmpProgressionLevelTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getModificationType"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CmpProgressionLevelTooltipView._getModificationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgression, step)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CmpProgressionLevelTooltipView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ModificationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FEATURE", 
    "NONE", 
    "PAIRMODIFICATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ModificationType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ModificationType"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getIsUnlocked", 
    "getLevel", 
    "getModifierType", 
    "getNameRes", 
    "getType", 
    "modifier", 
    "setIsUnlocked", 
    "setLevel", 
    "setNameRes", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.getIsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.getModifierType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.getNameRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.modifier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.setIsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.setNameRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl"
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl"
}

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel.setValues (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel.getValues (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel.setLocaleName (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel.getLocaleName (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusModel.getValuesType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.setNameRes (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.getType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.getIsUnlocked (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.getNameRes (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.getModifierType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.setIsUnlocked (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.modifier (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.PostProgressionLevelTooltipViewModel.setType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView._getModificationType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView._getIsUnlocked (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView._BaseProgressionLevelTooltipView__fillModifiers (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ModificationType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ModificationType - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ModificationType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CfgProgressionLevelTooltipView - **INHERITS** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CmpProgressionLevelTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CfgProgressionLevelTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CfgProgressionLevelTooltipView._getIsUnlocked (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CfgProgressionLevelTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CfgProgressionLevelTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CmpProgressionLevelTooltipView - **INHERITS** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CmpProgressionLevelTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CmpProgressionLevelTooltipView._getModificationType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.getValueType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.setValueKey (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.getValueKey (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.getIsDebuff (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.getValue (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.setIsDebuff (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.setValue (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BonusValueModel.setValueType (Runtime class dictionary)