# gui.impl.lobby.battle_results.tooltips_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.impl.lobby.battle_results.tooltips_packers
- **Objects:** 59
- **Updated:** 2026-12-02 11:10:57

## Objects

### gui.impl.lobby.battle_results.tooltips_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_results/tooltips_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BaseCaptureInfoModel", 
    "BattleEfficiencyTooltipsPacker", 
    "CapturePointsParameter", 
    "DETAILED_PARAMETERS_TO_TOOLTIP_MAP", 
    "DamageAssistedParameter", 
    "DamageBlockedByArmorParameter", 
    "DamageDealtParameter", 
    "DefencePointsParameter", 
    "DetailedPersonalEfficiencyItemModel", 
    "EfficiencyTooltipsPacker", 
    "KillsParameter", 
    "SpottedParameter", 
    "StunParameter", 
    "inspect"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CAPTURE_POINTS", 
    "DROPPED_CAPTURE_POINTS", 
    "_initialize", 
    "getCapturePoints", 
    "getDroppedCapturePoints", 
    "setCapturePoints", 
    "setDroppedCapturePoints"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel.getCapturePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel.getDroppedCapturePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel.setCapturePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel.setDroppedCapturePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.BattleEfficiencyTooltipsPacker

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.BattleEfficiencyTooltipsPacker._getEfficiencyParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (paramType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.BattleEfficiencyTooltipsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter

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

### gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter._DESCRIPTION

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter._ICON

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter._TITLE

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, playerResult, isAdditionalValuesVisible, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter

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

### gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter._DESCRIPTION

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter"
}

**Additional Topics:** XML and Game Configuration, Damage and Destruction, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter._ICON

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter"
}

**Additional Topics:** XML and Game Configuration, Damage and Destruction, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter._TITLE

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter"
}

**Additional Topics:** XML and Game Configuration, Damage and Destruction, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter.getValues

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter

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

### gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter._DESCRIPTION

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter"
}

**Additional Topics:** XML and Game Configuration, Armor and Protection, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter._ICON

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter"
}

**Additional Topics:** XML and Game Configuration, Armor and Protection, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter._TITLE

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter"
}

**Additional Topics:** XML and Game Configuration, Armor and Protection, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter.getValues

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter"
}

**Additional Topics:** Armor and Protection, Damage and Destruction, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter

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

### gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter._DESCRIPTION

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter"
}

**Additional Topics:** XML and Game Configuration, Damage and Destruction, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter._ICON

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter"
}

**Additional Topics:** XML and Game Configuration, Damage and Destruction, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter._TITLE

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter"
}

**Additional Topics:** XML and Game Configuration, Damage and Destruction, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter.getValues

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter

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

### gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter._DESCRIPTION

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter._ICON

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter._TITLE

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, playerResult, isAdditionalValuesVisible, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CRITICAL_DAMAGE", 
    "DAMAGE_ASSISTED", 
    "DAMAGE_BLOCKED_BY_ARMOR", 
    "DAMAGE_DEALT", 
    "KILLED", 
    "NO_DAMAGE_DIRECT_HITS_RECIEVEVD", 
    "PIERCINGS", 
    "RICKOCHETS_RECEIVED", 
    "SPOTTED", 
    "STUN", 
    "STUN_COUNT", 
    "_initialize", 
    "getParamType", 
    "getValue", 
    "setParamType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel.getParamType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel.setParamType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker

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

### gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker._EfficiencyTooltipsPacker__packDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (detailsModel, values, labels)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker._getEfficiencyParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (paramType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker.packTooltip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.KillsParameter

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

### gui.impl.lobby.battle_results.tooltips_packers.KillsParameter._DESCRIPTION

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.KillsParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_results.tooltips_packers.KillsParameter._ICON

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.KillsParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_results.tooltips_packers.KillsParameter._STATUS

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.KillsParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_results.tooltips_packers.KillsParameter._TITLE

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.KillsParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_results.tooltips_packers.KillsParameter.getStatuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.KillsParameter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.SpottedParameter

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

### gui.impl.lobby.battle_results.tooltips_packers.SpottedParameter._DESCRIPTION

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.SpottedParameter"
}

**Additional Topics:** XML and Game Configuration, Detection and Visibility, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.SpottedParameter._ICON

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.SpottedParameter"
}

**Additional Topics:** XML and Game Configuration, Detection and Visibility, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.SpottedParameter._TITLE

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.SpottedParameter"
}

**Additional Topics:** XML and Game Configuration, Detection and Visibility, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.tooltips_packers.StunParameter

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

### gui.impl.lobby.battle_results.tooltips_packers.StunParameter._DESCRIPTION

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.StunParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_results.tooltips_packers.StunParameter._ICON

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.StunParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_results.tooltips_packers.StunParameter._TITLE

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.StunParameter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_results.tooltips_packers.StunParameter.getValues

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.tooltips_packers.StunParameter"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.battle_results.tooltips_packers.StunParameter - **INHERITS** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers.StunParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.StunParameter._TITLE (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.StunParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.StunParameter._DESCRIPTION (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.StunParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.StunParameter._ICON (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.StunParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.StunParameter.getValues (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel.setValue (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel.getValue (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel.getParamType (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel.setParamType (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.DetailedPersonalEfficiencyItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.ITooltipPacker (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker._getEfficiencyParameter (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker._EfficiencyTooltipsPacker__packDetails (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.EfficiencyTooltipsPacker.packTooltip (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter - **INHERITS** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter._TITLE (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter._DESCRIPTION (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter._ICON (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.DamageAssistedParameter.getValues (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.KillsParameter - **INHERITS** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers.KillsParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.KillsParameter.getStatuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.KillsParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.KillsParameter._DESCRIPTION (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.KillsParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.KillsParameter._STATUS (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.KillsParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.KillsParameter._ICON (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.KillsParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.KillsParameter._TITLE (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers - **IMPORTS** -> inspect (Runtime module namespace reference)
- gui.impl.lobby.battle_results.tooltips_packers.SpottedParameter - **INHERITS** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers.SpottedParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.SpottedParameter._DESCRIPTION (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.SpottedParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.SpottedParameter._ICON (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.SpottedParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.SpottedParameter._TITLE (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter - **INHERITS** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter._TITLE (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter._DESCRIPTION (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter._ICON (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.DamageDealtParameter.getValues (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.BattleEfficiencyTooltipsPacker - **INHERITS** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.EfficiencyTooltipsPacker (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers.BattleEfficiencyTooltipsPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.BattleEfficiencyTooltipsPacker._getEfficiencyParameter (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter - **INHERITS** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter._TITLE (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter._DESCRIPTION (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter._ICON (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.CapturePointsParameter.getValues (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter - **INHERITS** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter._TITLE (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter._DESCRIPTION (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter._ICON (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.DefencePointsParameter.getValues (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter - **INHERITS** -> gui.battle_results.presenters.packers.tooltips.efficiency_tooltips.BaseParameter (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter._TITLE (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter._DESCRIPTION (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter._ICON (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.DamageBlockedByArmorParameter.getValues (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel.getCapturePoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel.setCapturePoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel.getDroppedCapturePoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.tooltips_packers.BaseCaptureInfoModel.setDroppedCapturePoints (Runtime class dictionary)