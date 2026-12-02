# gui.impl.lobby.crew.container_vews.service_record.service_record_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crew.container_vews.service_record.service_record_view
- **Objects:** 122
- **Updated:** 2026-12-02 11:11:23

## Objects

### gui.impl.lobby.crew.container_vews.service_record.service_record_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/container_vews/service_record/service_record_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AchievementModel", 
    "BigWorld", 
    "ContainerBase", 
    "IPersonalTab", 
    "R", 
    "ServiceRecordInteractionController", 
    "ServiceRecordView", 
    "ServiceRecordViewContext", 
    "ServiceRecordViewModel", 
    "TOOLTIPS_CONSTANTS", 
    "TankmanInfoComponent", 
    "TooltipConstants", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "backport", 
    "createBackportTooltipContent", 
    "dumpDossier", 
    "isRareAchievement", 
    "typing"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getAmount", 
    "getBlock", 
    "getIsRare", 
    "getName", 
    "setAmount", 
    "setBlock", 
    "setIsRare", 
    "setName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel.getAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel.getBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel.getIsRare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel.setAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel.setBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel.setIsRare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_ContainerBase__addComponents", 
    "_ContainerBase__callComponentMethod", 
    "_ContainerBase__createIterationController", 
    "_ContainerBase__removeComponents", 
    "_fillViewModel", 
    "_finalize", 
    "_getComponents", 
    "_getContext", 
    "_getInteractionControllerCls", 
    "_initialize", 
    "_onFocus", 
    "_onHidden", 
    "_onLoaded", 
    "_onLoading", 
    "_onReady", 
    "_onShown", 
    "_subscribe", 
    "_swapShowingStates", 
    "_swapStates", 
    "_unsubscribe", 
    "components", 
    "context", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "interactionCtrl", 
    "lifecycleEvents", 
    "refresh"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._ContainerBase__addComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._ContainerBase__callComponentMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._ContainerBase__createIterationController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._ContainerBase__removeComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._getComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._getInteractionControllerCls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._swapStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase.components

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase.context

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase.interactionCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase.lifecycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.IPersonalTab

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onChangeTankman", 
    "onStopAnimations"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.IPersonalTab.onChangeTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.IPersonalTab"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.IPersonalTab.onStopAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.IPersonalTab"
}

**Additional Topics:** Animation, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.R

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

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordInteractionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getEvents", 
    "_getEventsProvider", 
    "_onCacheResync", 
    "onChangeTankman"
  ], 
  "bases": [
    "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController"
  ]
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordInteractionController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordInteractionController._getEventsProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordInteractionController._onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordInteractionController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordInteractionController.onChangeTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "TITLE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_getComponents", 
    "_getContext", 
    "_getInteractionControllerCls", 
    "createToolTipContent", 
    "onChangeTankman", 
    "onStopAnimations", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ContainerBase", 
    "gui.impl.lobby.crew.personal_case.IPersonalTab", 
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView._getComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView"
}

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView._getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView._getInteractionControllerCls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView.onChangeTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView.onStopAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView"
}

**Additional Topics:** Animation, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_dossier", 
    "dossier", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewContext.dossier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewContext.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "getAchievementsList", 
    "getAchievementsListType", 
    "getAverageXP", 
    "getBattlesCount", 
    "getIsTankmanInVehicle", 
    "getRankIcon", 
    "getRankName", 
    "getTankmanInfoType", 
    "setAchievementsList", 
    "setAverageXP", 
    "setBattlesCount", 
    "setIsTankmanInVehicle", 
    "setRankIcon", 
    "setRankName", 
    "tankmanInfo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.getAchievementsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.getAchievementsListType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.getAverageXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.getIsTankmanInVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.getRankIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.getRankName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.getTankmanInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.setAchievementsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.setAverageXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.setBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.setIsTankmanInVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.setRankIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.setRankName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.tankmanInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_appLoader", 
    "_fillViewModel", 
    "_getEvents", 
    "_getViewModel", 
    "_itemsCache", 
    "_onChangeVehicle", 
    "_onPlayUniqueVoice", 
    "_onRetrain", 
    "_setTankmanInfo", 
    "_setVehicleInfo", 
    "createToolTip", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ComponentBase"
  ]
}

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent"
}

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent"
}

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent"
}

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent._onChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent._onPlayUniqueVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent"
}

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent._onRetrain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent"
}

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent._setTankmanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent"
}

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent._setVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent"
}

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent"
}

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.TooltipConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "COMMANDER_BONUS", 
    "CREW_SKILL_UNTRAINED", 
    "DIRECTIVE", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_FULLY_TRAINED", 
    "SKILL", 
    "SKILLS_EFFICIENCY", 
    "SKILL_ALT", 
    "SKIN", 
    "TANKMAN", 
    "TANKMAN_NOT_RECRUITED", 
    "UNIQUE_VOICEOVER_WITCHES", 
    "VEHICLE_CREW_MEMBER_IN_HANGAR", 
    "VEHICLE_PREVIEW_CREW_MEMBER", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.TooltipConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.TooltipConstants"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewFlags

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

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewFlags"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl"
}

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl"
}

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings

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

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.createBackportTooltipContent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (specialAlias=, specialArgs=, isSpecial=True, tooltip=, tooltipData=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.dumpDossier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.service_record.service_record_view.isRareAchievement

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achievement)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

## Relationships

- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel.setIsRare (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel.setName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel.getAmount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel.getIsRare (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel.setAmount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel.setBlock (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel.getName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.AchievementModel.getBlock (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.IPersonalTab - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.IPersonalTab - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.IPersonalTab.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.IPersonalTab - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.IPersonalTab.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView - **INHERITS** -> gui.impl.lobby.container_views.base.components.ContainerBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView - **INHERITS** -> gui.impl.lobby.crew.personal_case.IPersonalTab (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView._getComponents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView._getInteractionControllerCls (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordView._getContext (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordInteractionController - **INHERITS** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordInteractionController._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordInteractionController._onCacheResync (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordInteractionController.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordInteractionController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.getAverageXP (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.setAchievementsList (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.setIsTankmanInVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.setRankIcon (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.setRankName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.getTankmanInfoType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.setAverageXP (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.tankmanInfo (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.getRankName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.getIsTankmanInVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.getAchievementsListType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.setBattlesCount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.getAchievementsList (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewModel.getRankIcon (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewContext - **INHERITS** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewContext.dossier (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ServiceRecordViewContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._ContainerBase__callComponentMethod (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._getInteractionControllerCls (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._ContainerBase__removeComponents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._onReady (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._swapShowingStates (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._onHidden (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._onShown (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._onLoaded (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._swapStates (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase.context (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._onFocus (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase.interactionCtrl (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._getComponents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._ContainerBase__addComponents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase.lifecycleEvents (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._ContainerBase__createIterationController (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase.refresh (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase.components (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ContainerBase._getContext (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent - **INHERITS** -> gui.impl.lobby.container_views.base.components.ComponentBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent._getViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent._setVehicleInfo (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent._onChangeVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent._onPlayUniqueVoice (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent._onRetrain (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.TankmanInfoComponent._setTankmanInfo (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.TooltipConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view.TooltipConstants - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.service_record_view.TooltipConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.service_record_view - **IMPORTS** -> BigWorld (Runtime module namespace reference)