# frontline.gui.impl.lobby.tooltips.skill_order_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.impl.lobby.tooltips.skill_order_tooltip
- **Objects:** 65
- **Updated:** 2026-12-02 10:59:15

## Objects

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/impl/lobby/tooltips/skill_order_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "R", 
    "SkillOrderTooltip", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewModel", 
    "ViewSettings", 
    "absolute_import"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.R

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

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.SkillOrderTooltip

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewFlags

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

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewFlags"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl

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

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl"
}

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl"
}

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addArrayProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addBoolProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addMapProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addNumberProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, propertyType, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addPropertyAsPyObjectEntity

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Crew and Skills, Entities and Components

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addRealProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addResourceProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addStringProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addViewModelProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addViewProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._getArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._getBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._getMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._getNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._getReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._getString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, pyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel.commit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel.hold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Store and Purchases

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings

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

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewFlags - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewFlags.getViewType (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._setReal (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._getBool (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._getMap (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._getValue (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addResourceProperty (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addCommand (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._getViewModel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addStringProperty (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._setArray (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._setResource (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._getArray (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._getNumber (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addMapProperty (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addProperty (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._setNumber (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._setView (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel.rollback (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addArrayProperty (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._getView (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addRealProperty (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addNumberProperty (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._setMap (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._setString (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._getResource (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._getString (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel.hold (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._setBool (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addViewModelProperty (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel.transaction (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._setViewModel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._setValue (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._getReal (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addBoolProperty (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel._addViewProperty (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewModel.commit (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.SkillOrderTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings.clear (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings.flags (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings.proxy (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewSettings.model (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.skill_order_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)