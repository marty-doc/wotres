# gui.impl.lobby.crew.container_vews.quick_training.quick_training_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crew.container_vews.quick_training.quick_training_view
- **Objects:** 241
- **Updated:** 2026-12-02 11:11:22

## Objects

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/container_vews/quick_training/quick_training_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BaseCrewWidgetView", 
    "BooksListComponent", 
    "ContainerBase", 
    "FreeXpBookComponent", 
    "LearningResultsComponent", 
    "MentoringLicenseComponent", 
    "NO_TANKMAN", 
    "NO_VEHICLE_ID", 
    "QuickTrainingCrewWidget", 
    "QuickTrainingInteractionController", 
    "QuickTrainingView", 
    "QuickTrainingViewContext", 
    "QuickTrainingViewModel", 
    "R", 
    "SOUNDS", 
    "SoundGroups", 
    "TipsListComponent", 
    "ViewFlags", 
    "ViewSettings", 
    "crewBooksViewedCache", 
    "event_dispatcher", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_currentSlotAndTankman", 
    "_destroySubViews", 
    "_finalize", 
    "_findWidgetSlotNextIdx", 
    "_getAutoSelectWidget", 
    "_getCrewBySlotIDX", 
    "_getCrewTankmanIndex", 
    "_getCrewWidgetBaseData", 
    "_getEvents", 
    "_isCrewWidgetButtonBarVisible", 
    "_onAbout", 
    "_onBack", 
    "_onClose", 
    "_onEmptySlotAutoSelect", 
    "_onEmptySlotClick", 
    "_onHangar", 
    "_onLoading", 
    "_onTankmanSlotAutoSelect", 
    "_onTankmanSlotClick", 
    "_onVehicleLockChanged", 
    "_onWidgetChangeCrewClick", 
    "_onWidgetSlotClick", 
    "_setCrewWidget", 
    "_setWidgets", 
    "_subscribe", 
    "_unsubscribe", 
    "bringToFront", 
    "crewWidget", 
    "onBringToFront", 
    "onPrbEntitySwitched", 
    "viewModel", 
    "widgetAutoSelectSlot"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._currentSlotAndTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._destroySubViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._findWidgetSlotNextIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIDX)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._getAutoSelectWidget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIDX)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._getCrewBySlotIDX

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIDX)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._getCrewTankmanIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIDX, crew)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._getCrewWidgetBaseData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._isCrewWidgetButtonBarVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onAbout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onClose

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onEmptySlotAutoSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIDX)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onEmptySlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onTankmanSlotAutoSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanInvID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onTankmanSlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanInvID, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onVehicleLockChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, lockReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onWidgetChangeCrewClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID, slotIdx, currentViewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onWidgetSlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanInvID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._setCrewWidget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._setWidgets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.bringToFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.crewWidget

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.onBringToFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.widgetAutoSelectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_BooksListComponent__fillBookItemModel", 
    "_fillViewModel", 
    "_getEvents", 
    "_getViewModel", 
    "_onBookMouseEnter", 
    "_onBookSelected", 
    "_onBuyBook", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ComponentBase"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._BooksListComponent__fillBookItemModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, book, rewardBook, hiddenItems, canUseBook, isDisabled, hasError, hasMaxedTankmen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._onBookMouseEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jsonData, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._onBookSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jsonData, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._onBuyBook

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jsonData, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase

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

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._ContainerBase__addComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._ContainerBase__callComponentMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._ContainerBase__createIterationController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._ContainerBase__removeComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._getComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._getInteractionControllerCls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._swapStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.components

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.context

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.interactionCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.lifecycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_fillViewModel", 
    "_getEvents", 
    "_getViewModel", 
    "_onManualInput", 
    "_onSelected", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ComponentBase"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent._onManualInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jsonData, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent._onSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jsonData, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_fillViewModel", 
    "_getEvents", 
    "_getViewModel"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ComponentBase"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_fillViewModel", 
    "_getEvents", 
    "_getViewModel", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ComponentBase"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.NO_TANKMAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.NO_VEHICLE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_QuickTrainingCrewWidget__updatePossibleSkillsEfficiency", 
    "_QuickTrainingCrewWidget__updatePossibleSkillsViewModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_cachePossibleSkillsEfficiency", 
    "_cachePossibleSkillsLevels", 
    "_finalize", 
    "_getLastSkillLevelFormat", 
    "_getTankmanSkillProgress", 
    "_onSlotClick", 
    "_updateButtonsBar", 
    "clearPossibleSkillsLevelCache", 
    "updatePossibleSkillsLevel", 
    "updateVmSlotsData"
  ], 
  "bases": [
    "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._QuickTrainingCrewWidget__updatePossibleSkillsEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vmSlots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._QuickTrainingCrewWidget__updatePossibleSkillsViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vmSlots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._getLastSkillLevelFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lastSkillLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._getTankmanSkillProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._onSlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._updateButtonsBar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget.clearPossibleSkillsLevelCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget.updatePossibleSkillsLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, possibleSkillsLevels, skillsEffLevels)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget.updateVmSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vmSlotsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_QuickTrainingInteractionController__clearAllSelection", 
    "_QuickTrainingInteractionController__refreshStepperWithAcquiringXp", 
    "_QuickTrainingInteractionController__updatePossibleCrewXp", 
    "_getEvents", 
    "_getEventsProvider", 
    "_onBookMouseEnter", 
    "_onBookSelected", 
    "_onBuyBook", 
    "_onCancel", 
    "_onFreeXpManualInput", 
    "_onFreeXpMouseEnter", 
    "_onFreeXpSelected", 
    "_onFreeXpStepperUpdate", 
    "_onLearn", 
    "_onMentoringClick", 
    "_onPostProgression", 
    "_onServerSettingsChange", 
    "lobbyContext", 
    "onAbout", 
    "onCardMouseLeave", 
    "onChangeTankman", 
    "onEmptyWidgetSlotClick", 
    "onGlobalFreeXpChange", 
    "onGoodiesUpdate", 
    "onInventoryUpdate"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.controllers.InteractionController"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._QuickTrainingInteractionController__clearAllSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._QuickTrainingInteractionController__refreshStepperWithAcquiringXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._QuickTrainingInteractionController__updatePossibleCrewXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._getEventsProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onBookMouseEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bookId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onBookSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bookId, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onBuyBook

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bookId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onFreeXpManualInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onFreeXpMouseEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onFreeXpSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSelected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onFreeXpStepperUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onLearn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onMentoringClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Crew and Skills, Entities and Components

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onAbout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onCardMouseLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onChangeTankman

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onEmptyWidgetSlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onGlobalFreeXpChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onGoodiesUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_getCallbacks", 
    "_getComponents", 
    "_getContext", 
    "_getCrewWidgetBaseData", 
    "_getEvents", 
    "_getInteractionControllerCls", 
    "_goToProfile", 
    "_onAbout", 
    "_onCardMouseLeave", 
    "_onEmptySlotClick", 
    "_onFreeXpChange", 
    "_onGoodiesUpdate", 
    "_onInventoryChange", 
    "_onLoaded", 
    "_onLoading", 
    "_onTankmanSlotAutoSelect", 
    "_onTankmanSlotClick", 
    "onBringToFront", 
    "setSelectedTman", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ContainerBase", 
    "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getCrewWidgetBaseData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getInteractionControllerCls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._goToProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onAbout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onCardMouseLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Controls and Input

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onEmptySlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onFreeXpChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onGoodiesUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onInventoryChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onTankmanSlotAutoSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onTankmanSlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView.onBringToFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView.setSelectedTman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "_QuickTrainingViewContext__getComputableFreeXpValue", 
    "_QuickTrainingViewContext__getCrewBooks", 
    "_QuickTrainingViewContext__getCurrentVehicle", 
    "_QuickTrainingViewContext__setInitialCrewProperties", 
    "_QuickTrainingViewContext__updateWithNewTankman", 
    "accountMaxedTankmenCount", 
    "alreadyMaxedTankmanName", 
    "canCrewSelectBook", 
    "canCrewSelectFreeXp", 
    "canCrewSelectPersonalBook", 
    "canCurrentTankmanUseFreeXp", 
    "canCurrentTankmanUseMorePersonalBook", 
    "canCurrentTankmanUsePersonalBook", 
    "crew", 
    "crewBooks", 
    "crewTip", 
    "getAcquiringFreeXpValue", 
    "getPossibleCrewSkillsAndEfficiencies", 
    "hasCrewLowTrainedTman", 
    "hasCrewMaxedTman", 
    "hasCrewUntrainedTman", 
    "hasCurrTmanMaxSkillsEfficiency", 
    "hiddenShopItems", 
    "isAllCrewMaxTrained", 
    "isCurrTmanMaxTrained", 
    "isFullCrew", 
    "isMentoringLicenseEnabled", 
    "isSingleTankman", 
    "lobbyContext", 
    "maxPossibleXpCount", 
    "possibleMaxedTankmanName", 
    "postProgressionXp", 
    "rewardBook", 
    "selection", 
    "slotIdx", 
    "stepper", 
    "update", 
    "updateBooks", 
    "updateOnFreeXpGlobalChange", 
    "updateOnGlobalSync", 
    "updatePossibleCrewState", 
    "vehicle", 
    "vehicleID", 
    "willAllTmenGainMaxXp", 
    "willAnyTmanBeMaxed", 
    "xpConversionDiscount", 
    "xpDefaultConversionRate", 
    "xpDiscountConversionRate"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.context.TankmanContext"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext._QuickTrainingViewContext__getComputableFreeXpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext._QuickTrainingViewContext__getCrewBooks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext._QuickTrainingViewContext__getCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext._QuickTrainingViewContext__setInitialCrewProperties

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext._QuickTrainingViewContext__updateWithNewTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.accountMaxedTankmenCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.alreadyMaxedTankmanName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCrewSelectBook

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCrewSelectFreeXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCrewSelectPersonalBook

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCurrentTankmanUseFreeXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCurrentTankmanUseMorePersonalBook

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCurrentTankmanUsePersonalBook

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.crewBooks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.crewTip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.getAcquiringFreeXpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.getPossibleCrewSkillsAndEfficiencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.hasCrewLowTrainedTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.hasCrewMaxedTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.hasCrewUntrainedTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.hasCurrTmanMaxSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.hiddenShopItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.isAllCrewMaxTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.isCurrTmanMaxTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.isFullCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.isMentoringLicenseEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.isSingleTankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.maxPossibleXpCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.possibleMaxedTankmanName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.postProgressionXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.rewardBook

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.selection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.slotIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.stepper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.updateBooks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.updateOnFreeXpGlobalChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.updateOnGlobalSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.updatePossibleCrewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.vehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.willAllTmenGainMaxXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.willAnyTmanBeMaxed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.xpConversionDiscount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.xpDefaultConversionRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.xpDiscountConversionRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_initialize", 
    "books", 
    "freeXp", 
    "getBooksType", 
    "getFreeXpType", 
    "getIsAnyTankmanHasPerkLimit", 
    "getIsCurrentTankmanHasLowEfficiency", 
    "getIsCurrentTankmanHasPerkLimit", 
    "getIsWholeCrewHasPerkLimit", 
    "getLearningResultsType", 
    "getMentoringLicenseType", 
    "getNationName", 
    "getTankmanName", 
    "getTipsType", 
    "getVehicleName", 
    "goToProfile", 
    "learningResults", 
    "mentoringLicense", 
    "mouseLeave", 
    "setIsAnyTankmanHasPerkLimit", 
    "setIsCurrentTankmanHasLowEfficiency", 
    "setIsCurrentTankmanHasPerkLimit", 
    "setIsWholeCrewHasPerkLimit", 
    "setNationName", 
    "setTankmanName", 
    "setVehicleName", 
    "tips"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.common.base_crew_view_model.BaseCrewViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.books

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.freeXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getBooksType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getFreeXpType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getIsAnyTankmanHasPerkLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getIsCurrentTankmanHasLowEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getIsCurrentTankmanHasPerkLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getIsWholeCrewHasPerkLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getLearningResultsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getMentoringLicenseType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getNationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getTankmanName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getTipsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.learningResults

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.mentoringLicense

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setIsAnyTankmanHasPerkLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setIsCurrentTankmanHasLowEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setIsCurrentTankmanHasPerkLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setIsWholeCrewHasPerkLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setNationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setTankmanName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.tips

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.SOUNDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "COMMON_SOUND_SPACE", 
    "CONVERSION_AWARD", 
    "CREW_BOOKS_ENTRANCE", 
    "CREW_CHANGE_ROLE", 
    "CREW_LEARN_CLICK", 
    "CREW_PERK_UPGRADE", 
    "CREW_RESET_PERK_HUGE_LOSS", 
    "CREW_RESET_PERK_NO_LOSS", 
    "CREW_RESET_PERK_SELECTION", 
    "CREW_RESET_PERK_XP_LOSS", 
    "CREW_TANK_CLICK", 
    "CREW_TIPS_ERROR", 
    "CREW_TIPS_NOTIFICATION", 
    "MENTORING_LICENSE_AWARD", 
    "OVERLAY_HANGAR_GENERAL", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "OVERLAY_SOUND_SPACE", 
    "STATE_PLACE", 
    "STATE_PLACE_BARRAKS", 
    "STATE_PLACE_HANGAR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_TipsListComponent__fillErrorTips", 
    "_fillViewModel", 
    "_getViewModel"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ComponentBase"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent._TipsListComponent__fillErrorTips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tips, playSound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent"
}

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewFlags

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

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewFlags"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings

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

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.crewBooksViewedCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

## Relationships

- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent - **INHERITS** -> gui.impl.lobby.container_views.base.components.ComponentBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent._getViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.MentoringLicenseComponent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget - **INHERITS** -> gui.impl.lobby.crew.widget.crew_widget.CrewWidget (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget.clearPossibleSkillsLevelCache (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._getLastSkillLevelFormat (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget.updateVmSlotsData (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._getTankmanSkillProgress (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._onSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._QuickTrainingCrewWidget__updatePossibleSkillsViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._updateButtonsBar (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget._QuickTrainingCrewWidget__updatePossibleSkillsEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingCrewWidget.updatePossibleSkillsLevel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView - **INHERITS** -> gui.impl.lobby.container_views.base.components.ContainerBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView - **INHERITS** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView.onBringToFront (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView.setSelectedTman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onFreeXpChange (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onGoodiesUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onTankmanSlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getComponents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getInteractionControllerCls (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._goToProfile (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onInventoryChange (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onCardMouseLeave (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onTankmanSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onEmptySlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getCrewWidgetBaseData (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onAbout (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._getContext (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **INHERITS** -> gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._setWidgets (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.crewWidget (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onVehicleLockChanged (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onClose (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._isCrewWidgetButtonBarVisible (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onTankmanSlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onBack (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.widgetAutoSelectSlot (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onEmptySlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onWidgetChangeCrewClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onWidgetSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._getCrewTankmanIndex (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onHangar (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.onBringToFront (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._getCrewBySlotIDX (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._getAutoSelectWidget (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._getCrewWidgetBaseData (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._findWidgetSlotNextIdx (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onEmptySlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView.bringToFront (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._destroySubViews (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._setCrewWidget (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onTankmanSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._onAbout (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BaseCrewWidgetView._currentSlotAndTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent - **INHERITS** -> gui.impl.lobby.container_views.base.components.ComponentBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._BooksListComponent__fillBookItemModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._onBookMouseEnter (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._getViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._onBuyBook (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.BooksListComponent._onBookSelected (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **INHERITS** -> gui.impl.lobby.container_views.base.context.TankmanContext (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCurrentTankmanUseMorePersonalBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.isCurrTmanMaxTrained (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.getAcquiringFreeXpValue (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.vehicleID (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.updateBooks (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.xpDefaultConversionRate (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext._QuickTrainingViewContext__updateWithNewTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.crewBooks (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.selection (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCurrentTankmanUsePersonalBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.isFullCrew (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.crew (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.rewardBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.xpConversionDiscount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.maxPossibleXpCount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCrewSelectPersonalBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.xpDiscountConversionRate (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.stepper (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.hasCrewLowTrainedTman (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext._QuickTrainingViewContext__setInitialCrewProperties (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.crewTip (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.accountMaxedTankmenCount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCurrentTankmanUseFreeXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.getPossibleCrewSkillsAndEfficiencies (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext._QuickTrainingViewContext__getComputableFreeXpValue (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext._QuickTrainingViewContext__getCrewBooks (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.willAllTmenGainMaxXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.willAnyTmanBeMaxed (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.updatePossibleCrewState (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.updateOnGlobalSync (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.isAllCrewMaxTrained (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.hasCurrTmanMaxSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCrewSelectBook (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.hasCrewMaxedTman (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.slotIdx (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.hasCrewUntrainedTman (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.updateOnFreeXpGlobalChange (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.isMentoringLicenseEnabled (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.possibleMaxedTankmanName (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.canCrewSelectFreeXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext._QuickTrainingViewContext__getCurrentVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.postProgressionXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.alreadyMaxedTankmanName (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.hiddenShopItems (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewContext.isSingleTankman (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.SOUNDS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent - **INHERITS** -> gui.impl.lobby.container_views.base.components.ComponentBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent._getViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent._onSelected (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.FreeXpBookComponent._onManualInput (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.crew.common.base_crew_view_model.BaseCrewViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getMentoringLicenseType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getVehicleName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getTipsType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.mentoringLicense (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setTankmanName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getNationName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getFreeXpType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setIsCurrentTankmanHasLowEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setIsAnyTankmanHasPerkLimit (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.freeXp (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setVehicleName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getIsWholeCrewHasPerkLimit (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getIsCurrentTankmanHasPerkLimit (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getIsAnyTankmanHasPerkLimit (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setIsCurrentTankmanHasPerkLimit (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getLearningResultsType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setNationName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getBooksType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.books (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.setIsWholeCrewHasPerkLimit (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getTankmanName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.tips (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.learningResults (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingViewModel.getIsCurrentTankmanHasLowEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._ContainerBase__callComponentMethod (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._getInteractionControllerCls (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._ContainerBase__removeComponents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onReady (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._swapShowingStates (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onHidden (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onShown (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onLoaded (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._swapStates (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.context (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onFocus (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.interactionCtrl (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._getComponents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._ContainerBase__addComponents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.lifecycleEvents (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._ContainerBase__createIterationController (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.refresh (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase.components (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ContainerBase._getContext (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **INHERITS** -> gui.impl.lobby.container_views.base.controllers.InteractionController (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onFreeXpStepperUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onPostProgression (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onGlobalFreeXpChange (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onBookMouseEnter (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onBuyBook (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onBookSelected (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onFreeXpSelected (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onCancel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._QuickTrainingInteractionController__clearAllSelection (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onCardMouseLeave (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onFreeXpManualInput (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onFreeXpMouseEnter (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onLearn (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._QuickTrainingInteractionController__refreshStepperWithAcquiringXp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._QuickTrainingInteractionController__updatePossibleCrewXp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onAbout (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onEmptyWidgetSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController._onMentoringClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onGoodiesUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.QuickTrainingInteractionController.onInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent - **INHERITS** -> gui.impl.lobby.container_views.base.components.ComponentBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent._getViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.LearningResultsComponent._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent - **INHERITS** -> gui.impl.lobby.container_views.base.components.ComponentBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent._getViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent._TipsListComponent__fillErrorTips (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.TipsListComponent._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.quick_training_view.ViewSettings.model (Runtime property descriptor)