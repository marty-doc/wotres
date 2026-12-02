# gui.battle_results.presenters.packers.tooltips.efficiency_tooltips

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.presenters.packers.tooltips.efficiency_tooltips
- **Objects:** 99
- **Updated:** 2026-12-02 11:04:36

## Objects

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/presenters/packers/tooltips/efficiency_tooltips.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BaseParameter", 
    "CapturePointsParameter", 
    "CriticalDamageGroupModel", 
    "CriticalDamageTooltipModel", 
    "CriticalDamageTooltipPacker", 
    "DEATH_REASON_ALIVE", 
    "DamageAssistedParameter", 
    "DamageBlockedByArmorParameter", 
    "DamageDealtParameter", 
    "DefencePointsParameter", 
    "EfficiencyItemModel", 
    "EfficiencyParamConstants", 
    "EfficiencyTooltipsPacker", 
    "ITooltipPacker", 
    "KillsParameter", 
    "PARAMETERS_TO_TOOLTIP_MAP", 
    "R", 
    "SoftException", 
    "SpottedParameter", 
    "StunParameter", 
    "Unit", 
    "_IMG_PATH", 
    "_STR_PATH", 
    "fillResourcesArray", 
    "getArmorValues", 
    "getAssistValues", 
    "getCapturePointsValues", 
    "getDamageValues", 
    "getDefencePointsValues", 
    "getEnemies", 
    "getEnemyInfo", 
    "getKilledReasons", 
    "getPlayerResults", 
    "getStunValues", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_DESCRIPTION", 
    "_ICON", 
    "_ITEM_LABELS", 
    "_STATUS", 
    "_TITLE", 
    "_UNITS_TO_RESOURCE_IDS_MAP", 
    "getDescription", 
    "getIcon", 
    "getLables", 
    "getStatuses", 
    "getTitle", 
    "getValues"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getLables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_DESCRIPTION", 
    "_ICON", 
    "_ITEM_LABELS", 
    "_TITLE", 
    "getValues"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter._DESCRIPTION

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter._ICON

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter._TITLE

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, playerResult, isAdditionalValuesVisible, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CRITICAL_DEVICES", 
    "DESTROYED_DEVICES", 
    "DESTROYED_TANKMENS", 
    "_initialize", 
    "getDamageGroup", 
    "getValue", 
    "setDamageGroup", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Damage and Destruction, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel"
}

**Additional Topics:** Damage and Destruction, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel.getDamageGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel"
}

**Additional Topics:** Damage and Destruction, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel"
}

**Additional Topics:** Damage and Destruction, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel.setDamageGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel"
}

**Additional Topics:** Damage and Destruction, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel"
}

**Additional Topics:** Damage and Destruction, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel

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

**Additional Topics:** Damage and Destruction, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel"
}

**Additional Topics:** Damage and Destruction, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.getDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel"
}

**Additional Topics:** Damage and Destruction, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.getDetailsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel"
}

**Additional Topics:** Damage and Destruction, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.getParamType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel"
}

**Additional Topics:** Damage and Destruction, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.setDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel"
}

**Additional Topics:** Damage and Destruction, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.setParamType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel"
}

**Additional Topics:** Damage and Destruction, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker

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

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker._packDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, detailsModel, battleResults, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker._packDetailsGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (detailsModel, crits, groupType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker.packTooltip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DEATH_REASON_ALIVE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_DESCRIPTION", 
    "_ICON", 
    "_ITEM_LABELS", 
    "_TITLE", 
    "getValues"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter._DESCRIPTION

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter"
}

**Additional Topics:** XML and Game Configuration, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter._ICON

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter"
}

**Additional Topics:** XML and Game Configuration, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter._TITLE

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter"
}

**Additional Topics:** XML and Game Configuration, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter.getValues

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_DESCRIPTION", 
    "_ICON", 
    "_ITEM_LABELS", 
    "_TITLE", 
    "getValues"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
  ]
}

**Additional Topics:** Armor and Protection, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter._DESCRIPTION

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter"
}

**Additional Topics:** XML and Game Configuration, Armor and Protection, Damage and Destruction, Equipment and Consumables

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter._ICON

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter"
}

**Additional Topics:** XML and Game Configuration, Armor and Protection, Damage and Destruction, Equipment and Consumables

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter._TITLE

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter"
}

**Additional Topics:** XML and Game Configuration, Armor and Protection, Damage and Destruction, Equipment and Consumables

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter.getValues

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter"
}

**Additional Topics:** Armor and Protection, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_DESCRIPTION", 
    "_ICON", 
    "_ITEM_LABELS", 
    "_TITLE", 
    "getValues"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter._DESCRIPTION

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter"
}

**Additional Topics:** XML and Game Configuration, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter._ICON

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter"
}

**Additional Topics:** XML and Game Configuration, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter._TITLE

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter"
}

**Additional Topics:** XML and Game Configuration, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter.getValues

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_DESCRIPTION", 
    "_ICON", 
    "_ITEM_LABELS", 
    "_TITLE", 
    "getValues"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter._DESCRIPTION

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter._ICON

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter._TITLE

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, playerResult, isAdditionalValuesVisible, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getLabel", 
    "getValue", 
    "getValueType", 
    "setLabel", 
    "setValue", 
    "setValueType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.getValueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.setLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.setValueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyParamConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CAPTURE_POINTS", 
    "DAMAGE_ASSISTED", 
    "DAMAGE_BLOCKED_BY_ARMOR", 
    "DAMAGE_DEALT", 
    "DROPPED_CAPTURE_POINTS", 
    "KILLS", 
    "SPOTTED", 
    "STUN", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyParamConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyParamConstants"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_EfficiencyTooltipsPacker__packDetails", 
    "_TOOLTIPS", 
    "_getEfficiencyParameter", 
    "packTooltip"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.ITooltipPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker._EfficiencyTooltipsPacker__packDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (detailsModel, values, labels)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker._getEfficiencyParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (paramType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker.packTooltip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.ITooltipPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "packTooltip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.ITooltipPacker.packTooltip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.ITooltipPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_DESCRIPTION", 
    "_ICON", 
    "_STATUS", 
    "_TITLE", 
    "getStatuses"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter._DESCRIPTION

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter._ICON

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter._STATUS

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter._TITLE

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter.getStatuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.SpottedParameter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_DESCRIPTION", 
    "_ICON", 
    "_TITLE"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
  ]
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.SpottedParameter._DESCRIPTION

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.SpottedParameter"
}

**Additional Topics:** XML and Game Configuration, Detection and Visibility, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.SpottedParameter._ICON

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.SpottedParameter"
}

**Additional Topics:** XML and Game Configuration, Detection and Visibility, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.SpottedParameter._TITLE

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.SpottedParameter"
}

**Additional Topics:** XML and Game Configuration, Detection and Visibility, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_DESCRIPTION", 
    "_ICON", 
    "_ITEM_LABELS", 
    "_TITLE", 
    "getValues"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter._DESCRIPTION

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter._ICON

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter._TITLE

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter.getValues

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.Unit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "COUNT", 
    "SEC", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.Unit._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.Unit"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips._IMG_PATH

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips._STR_PATH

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.fillResourcesArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resources, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getArmorValues

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Armor and Protection, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getAssistValues

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getCapturePointsValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (playerResult)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getDamageValues

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getDefencePointsValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (playerResult)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getEnemies

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, result)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getEnemyInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userName, reusable, results)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getKilledReasons

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getPlayerResults

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleResults, userName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.getStunValues

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.ITooltipPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker._getEfficiencyParameter (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker._EfficiencyTooltipsPacker__packDetails (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker.packTooltip (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter - **INHERITS** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter._TITLE (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter._DESCRIPTION (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter._ICON (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CapturePointsParameter.getValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel.setValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel.getValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel.getDamageGroup (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageGroupModel.setDamageGroup (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyParamConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyParamConstants - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyParamConstants._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.SpottedParameter - **INHERITS** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.SpottedParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.SpottedParameter._DESCRIPTION (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.SpottedParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.SpottedParameter._ICON (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.SpottedParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.SpottedParameter._TITLE (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter - **INHERITS** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter._TITLE (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter._DESCRIPTION (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter._ICON (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DefencePointsParameter.getValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.setValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.setLabel (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.setValueType (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.getValueType (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.getLabel (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyItemModel.getValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.getDetailsType (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.getDetails (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.getParamType (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.setParamType (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipModel.setDetails (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter - **INHERITS** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter._TITLE (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter._DESCRIPTION (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter._ICON (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.StunParameter.getValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter - **INHERITS** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter._TITLE (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter._DESCRIPTION (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter._ICON (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageAssistedParameter.getValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter - **INHERITS** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter.getStatuses (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter._DESCRIPTION (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter._STATUS (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter._ICON (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.KillsParameter._TITLE (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getIcon (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getDescription (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getLables (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getStatuses (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter.getTitle (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.ITooltipPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker._packDetails (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker._packDetailsGroup (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.CriticalDamageTooltipPacker.packTooltip (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter - **INHERITS** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter._TITLE (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter._DESCRIPTION (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter._ICON (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageDealtParameter.getValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter - **INHERITS** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter._TITLE (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter._DESCRIPTION (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter._ICON (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.DamageBlockedByArmorParameter.getValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.ITooltipPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.ITooltipPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.ITooltipPacker.packTooltip (Runtime class dictionary)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.Unit - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.Unit - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.Unit._member_type_ (Runtime class dictionary)