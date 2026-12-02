# gui.impl.dialogs.dialog_template_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.dialogs.dialog_template_tooltip
- **Objects:** 9
- **Updated:** 2026-12-02 11:06:13

## Objects

### gui.impl.dialogs.dialog_template_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/dialogs/dialog_template_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DialogTemplateTooltip", 
    "TooltipType", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_DialogTemplateTooltip__isBackportTooltip", 
    "_DialogTemplateTooltip__tooltipFactory", 
    "_DialogTemplateTooltip__updateTooltipType", 
    "_DialogTemplateTooltip__viewModel", 
    "dispose", 
    "initialize", 
    "isBackportTooltip", 
    "tooltipFactory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip._DialogTemplateTooltip__updateTooltipType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip"
}

**Additional Topics:** User Interface

### gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip"
}

**Additional Topics:** User Interface

### gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip"
}

**Additional Topics:** User Interface

### gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip.isBackportTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip"
}

**Additional Topics:** User Interface

### gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip.tooltipFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip"
}

**Additional Topics:** User Interface

### gui.impl.dialogs.dialog_template_tooltip.TooltipType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ABSENT", 
    "BACKPORT", 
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

### gui.impl.dialogs.dialog_template_tooltip.TooltipType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialog_template_tooltip.TooltipType"
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip.dispose (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip.tooltipFactory (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip.initialize (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip._DialogTemplateTooltip__updateTooltipType (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialog_template_tooltip.DialogTemplateTooltip.isBackportTooltip (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_tooltip - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.dialogs.dialog_template_tooltip.TooltipType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_tooltip.TooltipType - **DECLARES_METHOD** -> gui.impl.dialogs.dialog_template_tooltip.TooltipType._member_type_ (Runtime class dictionary)