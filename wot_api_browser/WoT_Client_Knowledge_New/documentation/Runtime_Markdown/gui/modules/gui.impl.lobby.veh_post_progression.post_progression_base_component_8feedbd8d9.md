# gui.impl.lobby.veh_post_progression.post_progression_base_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.veh_post_progression.post_progression_base_component
- **Objects:** 179
- **Updated:** 2026-12-02 11:13:59

## Objects

### gui.impl.lobby.veh_post_progression.post_progression_base_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/veh_post_progression/post_progression_base_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "ACTION_TYPES", 
    "ActionState", 
    "ActionType", 
    "BonusModel", 
    "BonusValueModel", 
    "Event", 
    "EventManager", 
    "ModificationModel", 
    "MultiStepModel", 
    "PostProgressionActionState", 
    "PostProgressionActionTooltip", 
    "PostProgressionAvailability", 
    "PostProgressionBaseComponentView", 
    "PostProgressionCompletion", 
    "PostProgressionGridModel", 
    "R", 
    "RoleCategory", 
    "SingleStepModel", 
    "SlotCategories", 
    "VehicleState", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_ACTION_STATE_MAP", 
    "_ACTION_TOOLTIP_MAP", 
    "_ACTION_TYPE_MAP", 
    "_CATEGORY_MAP", 
    "_NOT_SELECTED_IDX", 
    "_SelectionProvider", 
    "absolute_import", 
    "aggregateKpi", 
    "iteritems", 
    "range", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ACTION_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BIT_PACK", 
    "FEATURE", 
    "MODIFICATION", 
    "PAIR_MODIFICATION"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ActionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CHANGEABLE", 
    "PERSISTENT", 
    "SELECTABLE", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ActionState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ActionState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ActionType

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ActionType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ActionType"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel.getLocaleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Localization and Text

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel.getValuesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel.setLocaleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Localization and Text

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel.setValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.getIsDebuff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.getValueKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.getValueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.setIsDebuff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.setValueKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.setValueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.Event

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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.Event"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getPriceType", 
    "getRoleCategory", 
    "price", 
    "setRoleCategory"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.post_progression.base_modification_model.BaseModificationModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel.getPriceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel.getRoleCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel.setRoleCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getModifications", 
    "getModificationsType", 
    "getParentId", 
    "getReceivedIdx", 
    "getSelectedIdx", 
    "setModifications", 
    "setParentId", 
    "setReceivedIdx", 
    "setSelectedIdx"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.getModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.getModificationsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.getParentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.getReceivedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.getSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.setModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.setParentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.setReceivedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.setSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionActionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CHANGEABLE", 
    "PERSISTENT", 
    "SELECTABLE", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionActionState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionActionState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionActionTooltip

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionActionTooltip._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionActionTooltip"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionAvailability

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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionAvailability._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionAvailability"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView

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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillChildrenArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, childrenArray, childrenIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillGridModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, grid, postProgression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillModificationsArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modsArray, modifications)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillRestrictionsModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, restrictionsModel, restrictions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMainStepSelectClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMultiStepSelectClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onViewRendered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__updateSelection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillBonusesArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusesArray, kpiList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillControlsModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, postProgression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modModel, modification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillMultiStepModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepModel, step, selectedModID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillPersistentBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses, postProgression, completion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillSingleStepModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepModel, step)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._notifyCustomState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._onMainStepActionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._onMultiStepActionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._parseTooltipEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._updateAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, availabilityReason, completion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionCompletion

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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionCompletion._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionCompletion"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "getMainSelectedIdx", 
    "getMainSteps", 
    "getMainStepsType", 
    "getMultiSteps", 
    "getMultiStepsType", 
    "onMainStepActionClick", 
    "onMainStepSelectClick", 
    "onMultiStepActionClick", 
    "onMultiStepSelectClick", 
    "onPrebattleSwitchToggleClick", 
    "setMainSelectedIdx", 
    "setMainSteps", 
    "setMultiSteps"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.getMainSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.getMainSteps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.getMainStepsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.getMultiSteps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.getMultiStepsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.setMainSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.setMainSteps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.setMultiSteps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.R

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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.RoleCategory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "FIREPOWER", 
    "MOBILITY", 
    "NONE", 
    "STEALTH", 
    "SURVIVABILITY", 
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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.RoleCategory._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.RoleCategory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getChildrenIds", 
    "getChildrenIdsType", 
    "getIsPrebattleSwitchEnabled", 
    "getIsPrebattleSwitchLocked", 
    "getModificationType", 
    "modification", 
    "setChildrenIds", 
    "setIsPrebattleSwitchEnabled", 
    "setIsPrebattleSwitchLocked"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.getChildrenIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.getChildrenIdsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.getIsPrebattleSwitchEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.getIsPrebattleSwitchLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.getModificationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.modification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.setChildrenIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.setIsPrebattleSwitchEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.setIsPrebattleSwitchLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.veh_post_progression.post_progression_base_component.SlotCategories

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "FIREPOWER", 
    "FIRESUPPORT", 
    "MOBILITY", 
    "ORDER", 
    "RECONNAISSANCE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "TACTICS", 
    "UNIVERSAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_VehicleState__getDefaultDisabledSwitchesState", 
    "_VehicleState__getDefaultFeaturesState", 
    "_VehicleState__getDefaultPairsState", 
    "_VehicleState__getDefaultUnlocksState", 
    "_disabledSwitches", 
    "_features", 
    "_pairs", 
    "_unlocks", 
    "addDisabledSwitch", 
    "addFeature", 
    "addUnlock", 
    "clean", 
    "disabledSwitches", 
    "features", 
    "getDefaultState", 
    "getPair", 
    "hasFeature", 
    "isEmpty", 
    "isResearchedTree", 
    "isSwitchDisabled", 
    "isUnlocked", 
    "pairs", 
    "removeDisabledSwitch", 
    "removeFeature", 
    "removePair", 
    "removeUnlock", 
    "setPair", 
    "toActionCDs", 
    "toBattleActionCDsPack", 
    "toRawData", 
    "toggleSwitchLayout", 
    "unlocks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState._VehicleState__getDefaultDisabledSwitchesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState._VehicleState__getDefaultFeaturesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState._VehicleState__getDefaultPairsState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState._VehicleState__getDefaultUnlocksState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.addDisabledSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.addFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.addUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.clean

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.disabledSwitches

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.features

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.getDefaultState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.getPair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.hasFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.isResearchedTree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.isSwitchDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.pairs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.removeDisabledSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.removeFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.removePair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.removeUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.setPair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID, pairTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.toActionCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.toBattleActionCDsPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.toRawData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.toggleSwitchLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.unlocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewFlags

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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewFlags"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl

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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings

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

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings"
}

### gui.impl.lobby.veh_post_progression.post_progression_base_component._NOT_SELECTED_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_SelectionProvider__invalidateRelations", 
    "_SelectionProvider__mainStepsBorder", 
    "_SelectionProvider__mainStepsSelection", 
    "_SelectionProvider__multiStepsSelection", 
    "_SelectionProvider__postProgression", 
    "getCustomProgressionState", 
    "getSelectedMainSteps", 
    "getSelectedMultiSteps", 
    "mergePostProgression", 
    "selectMainStep", 
    "selectMultiStep", 
    "setPostProgression"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider._SelectionProvider__invalidateRelations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Security and Validation

### gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.getCustomProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.getSelectedMainSteps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.getSelectedMultiSteps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.mergePostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.selectMainStep

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.selectMultiStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID, modID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.setPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.aggregateKpi

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.range"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.range"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.range"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.range"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.range"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_base_component.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_base_component.range"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

## Relationships

- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.post_progression.base_modification_model.BaseModificationModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel.getRoleCategory (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel.price (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel.setRoleCategory (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ModificationModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.setMultiSteps (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.getMainStepsType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.getMainSteps (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.setMainSteps (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.getMultiStepsType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.setMainSelectedIdx (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.getMultiSteps (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionGridModel.getMainSelectedIdx (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionActionTooltip - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionActionTooltip - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionActionTooltip._member_type_ (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.getSelectedMultiSteps (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.mergePostProgression (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.getCustomProgressionState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.selectMultiStep (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.setPostProgression (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider._SelectionProvider__invalidateRelations (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.selectMainStep (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component._SelectionProvider.getSelectedMainSteps (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMainStepSelectClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._finalize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillModification (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillMultiStepModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillRestrictionsModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillModificationsArray (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._addListeners (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillPersistentBonuses (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillGridModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillChildrenArray (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._onMultiStepActionClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__updateSelection (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._parseTooltipEvent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._notifyCustomState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillControlsModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._updateAll (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillSingleStepModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onViewRendered (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._onMainStepActionClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._updateVehicle (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMultiStepSelectClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView._fillBonusesArray (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.RoleCategory - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.RoleCategory - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.RoleCategory._member_type_ (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.setReceivedIdx (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.getReceivedIdx (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.getParentId (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.getModifications (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.setParentId (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.getSelectedIdx (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.setSelectedIdx (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.getModificationsType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.MultiStepModel.setModifications (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.getValueType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.setValueKey (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.getValueKey (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.getIsDebuff (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.getValue (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.setIsDebuff (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.setValue (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusValueModel.setValueType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionActionState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionActionState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionActionState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SlotCategories - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel.setValues (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel.getValues (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel.setLocaleName (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel.getLocaleName (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.BonusModel.getValuesType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionAvailability - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionAvailability - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionAvailability._member_type_ (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.removeDisabledSwitch (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.features (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState._VehicleState__getDefaultDisabledSwitchesState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState._VehicleState__getDefaultUnlocksState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.addFeature (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState._VehicleState__getDefaultPairsState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.getDefaultState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.isResearchedTree (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.removePair (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.addDisabledSwitch (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.isSwitchDisabled (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.toActionCDs (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.removeUnlock (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.toggleSwitchLayout (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.isEmpty (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.hasFeature (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.setPair (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.isUnlocked (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.toRawData (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.addUnlock (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.unlocks (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.getPair (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.disabledSwitches (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.pairs (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.removeFeature (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.toBattleActionCDsPack (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState.clean (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.VehicleState._VehicleState__getDefaultFeaturesState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager.hasAnyListener (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager.clear (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.EventManager.register (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.range - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.range.count (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.range - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.range.index (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.range - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.range.stop (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.range - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.range.start (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.range - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.range.step (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.range - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.range._newrange__getitem_slice (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ActionType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ActionType - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ActionType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.setIsPrebattleSwitchEnabled (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.setIsPrebattleSwitchLocked (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.setChildrenIds (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.getChildrenIds (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.getIsPrebattleSwitchEnabled (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.modification (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.getIsPrebattleSwitchLocked (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.getModificationType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.SingleStepModel.getChildrenIdsType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionCompletion - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionCompletion - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionCompletion._member_type_ (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ActionState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.ActionState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.ActionState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_base_component.Event - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.Event.clear (Runtime class dictionary)