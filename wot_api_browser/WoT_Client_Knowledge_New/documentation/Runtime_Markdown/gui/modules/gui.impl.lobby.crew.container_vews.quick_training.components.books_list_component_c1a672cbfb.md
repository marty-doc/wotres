# gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component
- **Objects:** 82
- **Updated:** 2026-12-02 11:11:19

## Objects

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/container_vews/quick_training/components/books_list_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BooksListComponent", 
    "ComponentBase", 
    "CrewBookMouseTooltip", 
    "QuickTrainingLostXpTooltip", 
    "R", 
    "TrainingBookModel", 
    "backport", 
    "jsonArgsConverter", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent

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

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._BooksListComponent__fillBookItemModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, book, rewardBook, hiddenItems, canUseBook, isDisabled, hasError, hasMaxedTankmen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._onBookMouseEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jsonData, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._onBookSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jsonData, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._onBuyBook

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jsonData, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_ComponentBase__subscribeToLifecycleEvents", 
    "_ComponentBase__unsubscribeFromLifecycleEvents", 
    "_fillViewModel", 
    "_finalize", 
    "_getEvents", 
    "_getViewModel", 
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
    "context", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "events", 
    "key", 
    "parent", 
    "refreshView", 
    "setData", 
    "viewModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._ComponentBase__subscribeToLifecycleEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Events and Handlers, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._ComponentBase__unsubscribeFromLifecycleEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Events and Handlers, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._swapStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.context

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.key

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.refreshView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.CrewBookMouseTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.QuickTrainingLostXpTooltip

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
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.QuickTrainingLostXpTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.QuickTrainingLostXpTooltip"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.R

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

**Additional Topics:** XML and Game Configuration, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "_initialize", 
    "getAdditionalText", 
    "getAvailableCount", 
    "getBookAddedXp", 
    "getCanAddMoreBooks", 
    "getCanBuyBook", 
    "getHasError", 
    "getHasPotentialLoss", 
    "getIcon", 
    "getIntCD", 
    "getIsDisabled", 
    "getIsPersonal", 
    "getIsPostProgressionShown", 
    "getMainText", 
    "getPostProgressionClaimCount", 
    "getSelectedCount", 
    "getTitle", 
    "getType", 
    "setAdditionalText", 
    "setAvailableCount", 
    "setBookAddedXp", 
    "setCanAddMoreBooks", 
    "setCanBuyBook", 
    "setHasError", 
    "setHasPotentialLoss", 
    "setIcon", 
    "setIntCD", 
    "setIsDisabled", 
    "setIsPersonal", 
    "setIsPostProgressionShown", 
    "setMainText", 
    "setPostProgressionClaimCount", 
    "setSelectedCount", 
    "setTitle", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getAdditionalText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getAvailableCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getBookAddedXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getCanAddMoreBooks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getCanBuyBook

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getHasError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getHasPotentialLoss

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getIsPersonal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getIsPostProgressionShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getMainText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getPostProgressionClaimCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getSelectedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setAdditionalText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setAvailableCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setBookAddedXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setCanAddMoreBooks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setCanBuyBook

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setHasError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setHasPotentialLoss

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setIsPersonal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setIsPostProgressionShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setMainText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setPostProgressionClaimCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setSelectedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.jsonArgsConverter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fields=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

## Relationships

- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setHasPotentialLoss (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getAvailableCount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setPostProgressionClaimCount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setBookAddedXp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setCanBuyBook (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setAdditionalText (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getHasError (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getSelectedCount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getIsPersonal (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setCanAddMoreBooks (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getIsPostProgressionShown (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setIntCD (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setIsPostProgressionShown (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getCanBuyBook (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setAvailableCount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setIsPersonal (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getCanAddMoreBooks (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getIntCD (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setHasError (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getPostProgressionClaimCount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getAdditionalText (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setSelectedCount (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getHasPotentialLoss (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getMainText (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.setMainText (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.TrainingBookModel.getBookAddedXp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.CrewBookMouseTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._ComponentBase__subscribeToLifecycleEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onReady (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._swapShowingStates (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onHidden (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._getViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onShown (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.events (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onLoaded (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.setData (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._swapStates (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._ComponentBase__unsubscribeFromLifecycleEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.parent (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onFocus (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.key (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.refreshView (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.ComponentBase.context (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent - **INHERITS** -> gui.impl.lobby.container_views.base.components.ComponentBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._BooksListComponent__fillBookItemModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._onBookMouseEnter (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._getViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._onBuyBook (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.BooksListComponent._onBookSelected (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.QuickTrainingLostXpTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.QuickTrainingLostXpTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.quick_training.components.books_list_component.QuickTrainingLostXpTooltip.viewModel (Runtime property descriptor)