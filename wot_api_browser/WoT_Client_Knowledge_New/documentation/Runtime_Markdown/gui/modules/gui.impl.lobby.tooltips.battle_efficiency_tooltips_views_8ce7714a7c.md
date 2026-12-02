# gui.impl.lobby.tooltips.battle_efficiency_tooltips_views

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.tooltips.battle_efficiency_tooltips_views
- **Objects:** 61
- **Updated:** 2026-12-02 11:13:40

## Objects

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tooltips/battle_efficiency_tooltips_views.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BattleEfficiencyTooltipsPacker", 
    "BattleResultsCriticalDamageTooltipView", 
    "BattleResultsStatsTooltipView", 
    "CriticalDamageTooltipModel", 
    "CriticalDamageTooltipPacker", 
    "EfficiencyTooltipModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "hasPresenter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleEfficiencyTooltipsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_TOOLTIPS", 
    "_getEfficiencyParameter"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleEfficiencyTooltipsPacker._getEfficiencyParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (paramType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleEfficiencyTooltipsPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BattleResultsCriticalDamageTooltipView__packContent", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "arenaUniqueID"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Damage and Destruction, Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView._BattleResultsCriticalDamageTooltipView__packContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (view, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView"
}

**Additional Topics:** Damage and Destruction, Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView"
}

**Additional Topics:** Damage and Destruction, Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView.arenaUniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattleResultsStatsTooltipView__packContent", 
    "_TOOLTIPS_PACKER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "arenaUniqueID"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView._BattleResultsStatsTooltipView__packContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (view, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView._TOOLTIPS_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView.arenaUniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CRITICAL_DAMAGE", 
    "_initialize", 
    "getDetails", 
    "getDetailsType", 
    "getParamType", 
    "setDetails", 
    "setParamType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Damage and Destruction, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel"
}

**Additional Topics:** Damage and Destruction, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel.getDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel"
}

**Additional Topics:** Damage and Destruction, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel.getDetailsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel"
}

**Additional Topics:** Damage and Destruction, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel.getParamType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel"
}

**Additional Topics:** Damage and Destruction, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel.setDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel"
}

**Additional Topics:** Damage and Destruction, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel.setParamType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel"
}

**Additional Topics:** Damage and Destruction, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_packDetails", 
    "_packDetailsGroup", 
    "packTooltip"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.ITooltipPacker"
  ]
}

**Additional Topics:** Damage and Destruction, Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker._packDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, detailsModel, battleResults, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker"
}

**Additional Topics:** Damage and Destruction, Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker._packDetailsGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (detailsModel, crits, groupType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker"
}

**Additional Topics:** Damage and Destruction, Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker.packTooltip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker"
}

**Additional Topics:** Damage and Destruction, Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getDetails", 
    "getDetailsType", 
    "getIcon", 
    "getStatuses", 
    "getStatusesType", 
    "getTitle", 
    "setDescription", 
    "setDetails", 
    "setIcon", 
    "setStatuses", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getDetailsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getStatusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.setDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.setStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.R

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

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl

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

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings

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

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.hasPresenter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView.arenaUniqueID (Runtime property descriptor)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsCriticalDamageTooltipView._BattleResultsCriticalDamageTooltipView__packContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView._TOOLTIPS_PACKER (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView.arenaUniqueID (Runtime property descriptor)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleResultsStatsTooltipView._BattleResultsStatsTooltipView__packContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getDetailsType (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.setDetails (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getDetails (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getStatuses (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.getStatusesType (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.EfficiencyTooltipModel.setStatuses (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.ITooltipPacker (Runtime class __bases__)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker._packDetails (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker._packDetailsGroup (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipPacker.packTooltip (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel.getDetailsType (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel.getDetails (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel.getParamType (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel.setParamType (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.CriticalDamageTooltipModel.setDetails (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleEfficiencyTooltipsPacker - **INHERITS** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker (Runtime class __bases__)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleEfficiencyTooltipsPacker - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.BattleEfficiencyTooltipsPacker._getEfficiencyParameter (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.battle_efficiency_tooltips_views.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)