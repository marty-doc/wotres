# gui.impl.lobby.winback.tooltips.selectable_reward_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.winback.tooltips.selectable_reward_tooltip
- **Objects:** 37
- **Updated:** 2026-12-02 11:14:11

## Objects

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/winback/tooltips/selectable_reward_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "R", 
    "SelectableRewardTooltip", 
    "SelectableRewardTooltipModel", 
    "ViewImpl", 
    "ViewSettings"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.R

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

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltip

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, isDiscount, researchDiscount, purchaseDiscount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getIsDiscount", 
    "getLevel", 
    "getPurchaseDiscount", 
    "getResearchDiscount", 
    "setIsDiscount", 
    "setLevel", 
    "setPurchaseDiscount", 
    "setResearchDiscount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel.getIsDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel.getPurchaseDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel.getResearchDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel.setIsDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel.setPurchaseDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel.setResearchDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl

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

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl"
}

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl"
}

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings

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

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel.getIsDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel.setPurchaseDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel.getPurchaseDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel.getResearchDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel.setResearchDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel.setIsDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltipModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltip - **DECLARES_METHOD** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.tooltips.selectable_reward_tooltip.SelectableRewardTooltip.viewModel (Runtime property descriptor)