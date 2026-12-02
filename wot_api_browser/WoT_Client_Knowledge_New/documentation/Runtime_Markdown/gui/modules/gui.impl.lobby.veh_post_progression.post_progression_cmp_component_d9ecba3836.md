# gui.impl.lobby.veh_post_progression.post_progression_cmp_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.veh_post_progression.post_progression_cmp_component
- **Objects:** 66
- **Updated:** 2026-12-02 11:14:00

## Objects

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cmp_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CmpPairModificationTooltipView", 
    "CmpProgressionLevelTooltipView", 
    "Event", 
    "PostProgressionAvailability", 
    "PostProgressionBaseComponentView", 
    "PostProgressionCmpComponentView", 
    "PostProgressionCmpViewModel", 
    "PostProgressionCompletion", 
    "PostProgressionStepState", 
    "ProgressionState", 
    "R", 
    "StepState", 
    "_MULTI_STEP_STATE_MAP", 
    "_SINGLE_STEP_STATE_MAP", 
    "absolute_import", 
    "cmp_helpers", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpPairModificationTooltipView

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
    "_getState", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpPairModificationTooltipView._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, step, modificationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpPairModificationTooltipView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpPairModificationTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, stepID, modificationId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpPairModificationTooltipView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpProgressionLevelTooltipView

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

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpProgressionLevelTooltipView._getModificationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgression, step)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpProgressionLevelTooltipView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.Event"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionAvailability

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AVAILABLE", 
    "NOT_EXISTS", 
    "VEH_IN_BATTLE", 
    "VEH_IN_BREAKER", 
    "VEH_IN_FORMATION", 
    "VEH_IN_QUEUE", 
    "VEH_IS_BROKEN", 
    "VEH_IS_RENTED", 
    "VEH_IS_RENT_OVER", 
    "VEH_NOT_ELITE", 
    "VEH_NOT_IN_INVENTORY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionAvailability._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionAvailability"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "_PostProgressionBaseComponentView__fillChildrenArray", 
    "_PostProgressionBaseComponentView__fillGridModel", 
    "_PostProgressionBaseComponentView__fillModificationsArray", 
    "_PostProgressionBaseComponentView__fillRestrictionsModel", 
    "_PostProgressionBaseComponentView__onMainStepSelectClick", 
    "_PostProgressionBaseComponentView__onMultiStepSelectClick", 
    "_PostProgressionBaseComponentView__onViewRendered", 
    "_PostProgressionBaseComponentView__updateSelection", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_eventManager", 
    "_fillBonusesArray", 
    "_fillControlsModel", 
    "_fillModification", 
    "_fillMultiStepModel", 
    "_fillPersistentBonuses", 
    "_fillSingleStepModel", 
    "_finalize", 
    "_initialize", 
    "_notifyCustomState", 
    "_onLoading", 
    "_onMainStepActionClick", 
    "_onMultiStepActionClick", 
    "_parseTooltipEvent", 
    "_removeListeners", 
    "_selectionProvider", 
    "_updateAll", 
    "_updateVehicle", 
    "_updateViewModel", 
    "_vehicle", 
    "onCustomProgressionState", 
    "onViewRendered", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillChildrenArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, childrenArray, childrenIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillGridModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, grid, postProgression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillModificationsArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modsArray, modifications)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillRestrictionsModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, restrictionsModel, restrictions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMainStepSelectClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMultiStepSelectClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onViewRendered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__updateSelection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillBonusesArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusesArray, kpiList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillControlsModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, postProgression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modModel, modification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillMultiStepModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepModel, step, selectedModID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillPersistentBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses, postProgression, completion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillSingleStepModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepModel, step)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._notifyCustomState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._onMainStepActionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._onMultiStepActionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._parseTooltipEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._updateAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, availabilityReason, completion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_PostProgressionCmpComponentView__onApplyAction", 
    "_PostProgressionCmpComponentView__onExitAction", 
    "_PostProgressionCmpComponentView__onResetAction", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_fillControlsModel", 
    "_fillMultiStepModel", 
    "_fillPersistentBonuses", 
    "_fillSingleStepModel", 
    "_removeListeners", 
    "_updateVehicle", 
    "_updateViewModel", 
    "createToolTipContent", 
    "invalidateVehicle", 
    "onExitAction", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._PostProgressionCmpComponentView__onApplyAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._PostProgressionCmpComponentView__onExitAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._PostProgressionCmpComponentView__onResetAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._fillControlsModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._fillMultiStepModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepModel, step, selectedModID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._fillPersistentBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses, postProgression, completion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._fillSingleStepModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepModel, step)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._updateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, availabilityReason, completion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView.invalidateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "compareControl", 
    "getCompareControlType", 
    "onExitAction"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel.compareControl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel.getCompareControlType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCompletion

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCompletion._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCompletion"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionStepState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "LOCKED", 
    "RECEIVED", 
    "RESTRICTED", 
    "UNLOCKED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionStepState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionStepState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.ProgressionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FINAL", 
    "INITIAL", 
    "TRANSITIONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.ProgressionState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.ProgressionState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.R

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

**Additional Topics:** XML and Game Configuration, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.StepState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AVAILABLEPURCHASE", 
    "RECEIVED", 
    "RESTRICTED", 
    "UNAVAILABLELOCKED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.StepState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.StepState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

## Relationships

- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionStepState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionStepState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionStepState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers (Runtime module namespace reference)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel.getCompareControlType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel.compareControl (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionAvailability - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionAvailability - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionAvailability._member_type_ (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.ProgressionState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.ProgressionState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.ProgressionState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMainStepSelectClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._finalize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillModification (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillMultiStepModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillRestrictionsModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillModificationsArray (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._addListeners (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillPersistentBonuses (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillGridModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillChildrenArray (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._onMultiStepActionClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__updateSelection (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._parseTooltipEvent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._notifyCustomState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillControlsModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._updateAll (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillSingleStepModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onViewRendered (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._onMainStepActionClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._updateVehicle (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMultiStepSelectClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillBonusesArray (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpPairModificationTooltipView - **INHERITS** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpPairModificationTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpPairModificationTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpPairModificationTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpPairModificationTooltipView._getState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.StepState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.StepState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.StepState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCompletion - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCompletion - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCompletion._member_type_ (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.Event - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.Event.clear (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView - **INHERITS** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._fillMultiStepModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._addListeners (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._PostProgressionCmpComponentView__onExitAction (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._updateVehicle (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._fillPersistentBonuses (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView.invalidateVehicle (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._fillControlsModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._fillSingleStepModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._PostProgressionCmpComponentView__onApplyAction (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._PostProgressionCmpComponentView__onResetAction (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpProgressionLevelTooltipView - **INHERITS** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpProgressionLevelTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpProgressionLevelTooltipView._getModificationType (Runtime class dictionary)