# open_bundle.gui.impl.lobby.decorators

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/open_bundle.gui.impl.lobby.decorators
- **Objects:** 8
- **Updated:** 2026-12-02 11:22:20

## Objects

### open_bundle.gui.impl.lobby.decorators

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/gui/impl/lobby/decorators.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BattlePassCoinTooltipView", 
    "BattlePassTalerTooltip", 
    "BoxTooltip", 
    "R", 
    "absolute_import", 
    "createTooltipContentDecorator", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Python API and Object Model, Store and Purchases

### open_bundle.gui.impl.lobby.decorators.BattlePassCoinTooltipView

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

**Additional Topics:** User Interface, Battle Logic, Python API and Object Model, Store and Purchases

### open_bundle.gui.impl.lobby.decorators.BattlePassCoinTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.decorators.BattlePassCoinTooltipView"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Python API and Object Model

### open_bundle.gui.impl.lobby.decorators.BattlePassTalerTooltip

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

**Additional Topics:** Battle Logic, User Interface, Python API and Object Model, Store and Purchases

### open_bundle.gui.impl.lobby.decorators.BattlePassTalerTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.decorators.BattlePassTalerTooltip"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Python API and Object Model

### open_bundle.gui.impl.lobby.decorators.BoxTooltip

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
    "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase"
  ]
}

**Additional Topics:** User Interface, Python API and Object Model, Store and Purchases

### open_bundle.gui.impl.lobby.decorators.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Python API and Object Model, Resources and Configuration

### open_bundle.gui.impl.lobby.decorators.createTooltipContentDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Python API and Object Model, Store and Purchases

## Relationships

- open_bundle.gui.impl.lobby.decorators.BattlePassCoinTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- open_bundle.gui.impl.lobby.decorators.BattlePassCoinTooltipView - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.decorators.BattlePassCoinTooltipView.viewModel (Runtime property descriptor)
- open_bundle.gui.impl.lobby.decorators.BoxTooltip - **INHERITS** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase (Runtime class __bases__)
- open_bundle.gui.impl.lobby.decorators - **IMPORTS** -> typing (Runtime module namespace reference)
- open_bundle.gui.impl.lobby.decorators.BattlePassTalerTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- open_bundle.gui.impl.lobby.decorators.BattlePassTalerTooltip - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.decorators.BattlePassTalerTooltip.viewModel (Runtime property descriptor)