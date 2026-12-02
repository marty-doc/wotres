# one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view
- **Objects:** 11
- **Updated:** 2026-12-02 11:22:13

## Objects

### one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/tooltips/otg_equipment_set_tooltip_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "AdditionalRewardsTooltip", 
    "OTGEquipmentSetTooltipView", 
    "R", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillBonusesArray", 
    "_getHeader", 
    "_getHeaderCount", 
    "_getHeaderWithCount", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip._fillBonusesArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonusModels, array)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip._getHeaderCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip._getHeaderWithCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.OTGEquipmentSetTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getHeader"
  ], 
  "bases": [
    "gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.OTGEquipmentSetTooltipView._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.OTGEquipmentSetTooltipView"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.R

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

**Additional Topics:** User Interface, XML and Game Configuration, Resources and Configuration

## Relationships

- one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.OTGEquipmentSetTooltipView - **INHERITS** -> gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.OTGEquipmentSetTooltipView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_equipment_set_tooltip_view.OTGEquipmentSetTooltipView._getHeader (Runtime class dictionary)