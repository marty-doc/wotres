# gui.impl.lobby.vehicle_compare.modifications_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.vehicle_compare.modifications_panel
- **Objects:** 74
- **Updated:** 2026-12-02 11:14:03

## Objects

### gui.impl.lobby.vehicle_compare.modifications_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/vehicle_compare/modifications_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ActionType", 
    "BaseProgressionLevelTooltipView", 
    "CmpPanelPairModificationTooltipView", 
    "CompareModificationModel", 
    "CompareModificationsPanelView", 
    "CompareModificationsPanelViewModel", 
    "CompareStepModel", 
    "PostProgressionActionTooltip", 
    "PostProgressionCompletion", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_ACTION_TOOLTIP_MAP", 
    "cmp_helpers", 
    "shared_events", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.modifications_panel.ActionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "MODIFICATION", 
    "MODIFICATIONWITHFEATURE", 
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

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.modifications_panel.ActionType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ActionType"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView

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

### gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView._BaseProgressionLevelTooltipView__fillModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, modifiers, modification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView._getIsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, step)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView._getModificationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgression, step)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, stepID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CmpPanelPairModificationTooltipView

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
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView"
  ]
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CmpPanelPairModificationTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, stepID, modificationId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CmpPanelPairModificationTooltipView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "UNDEFINED", 
    "_initialize", 
    "getParentStepId", 
    "setParentStepId"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.post_progression.base_modification_model.BaseModificationModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel.getParentStepId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel.setParentStepId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_CompareModificationsPanelView__addListeners", 
    "_CompareModificationsPanelView__fillModificationModel", 
    "_CompareModificationsPanelView__onClearModifications", 
    "_CompareModificationsPanelView__onClose", 
    "_CompareModificationsPanelView__onConfigureModifications", 
    "_CompareModificationsPanelView__parseTooltipEvent", 
    "_CompareModificationsPanelView__removeListeners", 
    "_CompareModificationsPanelView__updateSteps", 
    "_CompareModificationsPanelView__vehItem", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "createToolTipContent", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__fillModificationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modificationModel, step, postProgression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__onClearModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__onConfigureModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__parseTooltipEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__updateSteps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepsArray, suitableSteps, postProgression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getIsEmpty", 
    "getSteps", 
    "getStepsType", 
    "onClearModifications", 
    "onClose", 
    "onConfigureModifications", 
    "setIsEmpty", 
    "setSteps"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel.getIsEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel.getSteps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel.getStepsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel.setIsEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel.setSteps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIsInstalled", 
    "getLevel", 
    "getModificationType", 
    "modification", 
    "setIsInstalled", 
    "setLevel"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.post_progression.base_step_model.BaseStepModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.getIsInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.getModificationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.modification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.setIsInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.modifications_panel.PostProgressionActionTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "FEATURE", 
    "MULTIMOD", 
    "ROLESLOT", 
    "SIMPLEMOD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_compare.modifications_panel.PostProgressionActionTooltip._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.PostProgressionActionTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_compare.modifications_panel.PostProgressionCompletion

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "EMPTY", 
    "FULL", 
    "PARTIAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_compare.modifications_panel.PostProgressionCompletion._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.PostProgressionCompletion"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_compare.modifications_panel.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewFlags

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

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewFlags"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl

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

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings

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

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings"
}

## Relationships

- gui.impl.lobby.vehicle_compare.modifications_panel.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel.getSteps (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel.getIsEmpty (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel.setIsEmpty (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel.setSteps (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel.getStepsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView._getModificationType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView._getIsUnlocked (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView._BaseProgressionLevelTooltipView__fillModifiers (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.post_progression.base_modification_model.BaseModificationModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel.getParentStepId (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel.setParentStepId (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CmpPanelPairModificationTooltipView - **INHERITS** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.CmpPanelPairModificationTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CmpPanelPairModificationTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.vehicle_compare.modifications_panel - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers (Runtime module namespace reference)
- gui.impl.lobby.vehicle_compare.modifications_panel.ActionType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.ActionType - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.ActionType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.PostProgressionActionTooltip - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.PostProgressionActionTooltip - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.PostProgressionActionTooltip._member_type_ (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.post_progression.base_step_model.BaseStepModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.getIsInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.setIsInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.modification (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.getModificationType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.modifications_panel.PostProgressionCompletion - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.PostProgressionCompletion - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.PostProgressionCompletion._member_type_ (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__onClearModifications (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView.update (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__onConfigureModifications (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__updateSteps (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__fillModificationModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__parseTooltipEvent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__removeListeners (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__onClose (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__addListeners (Runtime class dictionary)