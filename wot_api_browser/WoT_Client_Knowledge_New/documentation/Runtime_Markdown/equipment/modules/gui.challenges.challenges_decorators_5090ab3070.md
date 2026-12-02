# gui.challenges.challenges_decorators

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.challenges.challenges_decorators
- **Objects:** 14
- **Updated:** 2026-12-02 11:04:45

## Objects

### gui.challenges.challenges_decorators

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/challenges/challenges_decorators.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BattlePassCoinTooltipView", 
    "BattlePassTalerTooltip", 
    "BoxTooltip", 
    "ChallengesShieldsTooltip", 
    "R", 
    "RewardCompensationTooltip", 
    "absolute_import", 
    "checkIsEnabled", 
    "createTooltipContentDecorator", 
    "functools"
  ]
}

**Additional Topics:** User Interface, Python API and Object Model

### gui.challenges.challenges_decorators.BattlePassCoinTooltipView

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

**Additional Topics:** User Interface, Battle Logic, Python API and Object Model

### gui.challenges.challenges_decorators.BattlePassCoinTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_decorators.BattlePassCoinTooltipView"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Python API and Object Model

### gui.challenges.challenges_decorators.BattlePassTalerTooltip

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

**Additional Topics:** Battle Logic, User Interface, Python API and Object Model

### gui.challenges.challenges_decorators.BattlePassTalerTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_decorators.BattlePassTalerTooltip"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Python API and Object Model

### gui.challenges.challenges_decorators.BoxTooltip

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

**Additional Topics:** User Interface, Python API and Object Model

### gui.challenges.challenges_decorators.ChallengesShieldsTooltip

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

**Additional Topics:** User Interface, Python API and Object Model

### gui.challenges.challenges_decorators.ChallengesShieldsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_decorators.ChallengesShieldsTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Python API and Object Model

### gui.challenges.challenges_decorators.R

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

### gui.challenges.challenges_decorators.RewardCompensationTooltip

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

**Additional Topics:** User Interface, Progression and Economy, Python API and Object Model

### gui.challenges.challenges_decorators.RewardCompensationTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initialBonus, compensationBonus, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_decorators.RewardCompensationTooltip"
}

**Additional Topics:** User Interface, Progression and Economy, Python API and Object Model

### gui.challenges.challenges_decorators.RewardCompensationTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_decorators.RewardCompensationTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Python API and Object Model

### gui.challenges.challenges_decorators.checkIsEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Python API and Object Model

### gui.challenges.challenges_decorators.createTooltipContentDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Python API and Object Model

## Relationships

- gui.challenges.challenges_decorators.BattlePassCoinTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.challenges.challenges_decorators.BattlePassCoinTooltipView - **DECLARES_PROPERTY** -> gui.challenges.challenges_decorators.BattlePassCoinTooltipView.viewModel (Runtime property descriptor)
- gui.challenges.challenges_decorators.BoxTooltip - **INHERITS** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase (Runtime class __bases__)
- gui.challenges.challenges_decorators.ChallengesShieldsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.challenges.challenges_decorators.ChallengesShieldsTooltip - **DECLARES_PROPERTY** -> gui.challenges.challenges_decorators.ChallengesShieldsTooltip.viewModel (Runtime property descriptor)
- gui.challenges.challenges_decorators.RewardCompensationTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.challenges.challenges_decorators.RewardCompensationTooltip - **DECLARES_METHOD** -> gui.challenges.challenges_decorators.RewardCompensationTooltip._onLoading (Runtime class dictionary)
- gui.challenges.challenges_decorators.RewardCompensationTooltip - **DECLARES_PROPERTY** -> gui.challenges.challenges_decorators.RewardCompensationTooltip.viewModel (Runtime property descriptor)
- gui.challenges.challenges_decorators.BattlePassTalerTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.challenges.challenges_decorators.BattlePassTalerTooltip - **DECLARES_PROPERTY** -> gui.challenges.challenges_decorators.BattlePassTalerTooltip.viewModel (Runtime property descriptor)
- gui.challenges.challenges_decorators - **IMPORTS** -> functools (Runtime module namespace reference)