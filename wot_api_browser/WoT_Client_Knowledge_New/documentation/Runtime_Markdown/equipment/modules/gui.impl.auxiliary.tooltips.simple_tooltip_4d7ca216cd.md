# gui.impl.auxiliary.tooltips.simple_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.auxiliary.tooltips.simple_tooltip
- **Objects:** 15
- **Updated:** 2026-12-02 11:06:03

## Objects

### gui.impl.auxiliary.tooltips.simple_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/auxiliary/tooltips/simple_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DecoratedTooltipWindow", 
    "HeaderType", 
    "R", 
    "SimpleIconTooltipView", 
    "SimpleTooltipContent", 
    "absolute_import", 
    "createSimpleIconTooltip", 
    "createSimpleTooltip", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.tooltips.simple_tooltip.DecoratedTooltipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_onReady", 
    "_posX", 
    "_posY", 
    "move"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.tooltips.simple_tooltip.DecoratedTooltipWindow._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.tooltips.simple_tooltip.DecoratedTooltipWindow"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.tooltips.simple_tooltip.DecoratedTooltipWindow.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.tooltips.simple_tooltip.DecoratedTooltipWindow"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.tooltips.simple_tooltip.HeaderType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ALERT", 
    "ATTENTION", 
    "BLOCKER", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.tooltips.simple_tooltip.HeaderType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.tooltips.simple_tooltip.HeaderType"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.tooltips.simple_tooltip.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.impl.auxiliary.tooltips.simple_tooltip.SimpleIconTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_SimpleIconTooltipView__body", 
    "_SimpleIconTooltipView__header", 
    "_SimpleIconTooltipView__headerType", 
    "_SimpleIconTooltipView__icon", 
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

**Additional Topics:** User Interface

### gui.impl.auxiliary.tooltips.simple_tooltip.SimpleIconTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.tooltips.simple_tooltip.SimpleIconTooltipView"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.tooltips.simple_tooltip.SimpleIconTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tooltips.simple_tooltip.SimpleIconTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.auxiliary.tooltips.simple_tooltip.SimpleTooltipContent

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
    "frameworks.wulf.view.view.View"
  ]
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.tooltips.simple_tooltip.SimpleTooltipContent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header, body, note, alert)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.auxiliary.tooltips.simple_tooltip.SimpleTooltipContent"
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.tooltips.simple_tooltip.SimpleTooltipContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tooltips.simple_tooltip.SimpleTooltipContent"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.auxiliary.tooltips.simple_tooltip.createSimpleIconTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.auxiliary.tooltips.simple_tooltip.createSimpleTooltip

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.auxiliary.tooltips.simple_tooltip.HeaderType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.auxiliary.tooltips.simple_tooltip.HeaderType - **DECLARES_METHOD** -> gui.impl.auxiliary.tooltips.simple_tooltip.HeaderType._member_type_ (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.simple_tooltip.SimpleTooltipContent - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.auxiliary.tooltips.simple_tooltip.SimpleTooltipContent - **DECLARES_METHOD** -> gui.impl.auxiliary.tooltips.simple_tooltip.SimpleTooltipContent._onLoading (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.simple_tooltip.SimpleTooltipContent - **DECLARES_PROPERTY** -> gui.impl.auxiliary.tooltips.simple_tooltip.SimpleTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.auxiliary.tooltips.simple_tooltip.SimpleIconTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.auxiliary.tooltips.simple_tooltip.SimpleIconTooltipView - **DECLARES_METHOD** -> gui.impl.auxiliary.tooltips.simple_tooltip.SimpleIconTooltipView._onLoading (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.simple_tooltip.SimpleIconTooltipView - **DECLARES_PROPERTY** -> gui.impl.auxiliary.tooltips.simple_tooltip.SimpleIconTooltipView.viewModel (Runtime property descriptor)
- gui.impl.auxiliary.tooltips.simple_tooltip.DecoratedTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.auxiliary.tooltips.simple_tooltip.DecoratedTooltipWindow - **DECLARES_METHOD** -> gui.impl.auxiliary.tooltips.simple_tooltip.DecoratedTooltipWindow.move (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.simple_tooltip.DecoratedTooltipWindow - **DECLARES_METHOD** -> gui.impl.auxiliary.tooltips.simple_tooltip.DecoratedTooltipWindow._onReady (Runtime class dictionary)
- gui.impl.auxiliary.tooltips.simple_tooltip - **IMPORTS** -> typing (Runtime module namespace reference)