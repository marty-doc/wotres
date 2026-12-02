# comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip
- **Objects:** 35
- **Updated:** 2026-12-02 10:58:22

## Objects

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/tooltips/battles_indicator_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BattlesIndicatorTooltip", 
    "BattlesIndicatorTooltipModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BattlesIndicatorTooltip__params", 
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

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltip"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getSoloBattlesCount", 
    "getStatisticsMode", 
    "getSuperPlatoonBattlesCount", 
    "setSoloBattlesCount", 
    "setStatisticsMode", 
    "setSuperPlatoonBattlesCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel.getSoloBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel.getStatisticsMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel.getSuperPlatoonBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel.setSoloBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel.setStatisticsMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel.setSuperPlatoonBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Resources and Configuration

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings.flags (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings.proxy (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewSettings.model (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel.getStatisticsMode (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel.getSuperPlatoonBattlesCount (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel.setSuperPlatoonBattlesCount (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel.getSoloBattlesCount (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel.setSoloBattlesCount (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltipModel.setStatisticsMode (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.BattlesIndicatorTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.battles_indicator_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)