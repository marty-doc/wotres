# one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward
- **Objects:** 25
- **Updated:** 2026-12-02 11:22:11

## Objects

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/awards/bonus_vehicles_reward.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BonusVehiclesRewardView", 
    "BranchRewardView", 
    "MainViews", 
    "R", 
    "RewardType", 
    "absolute_import", 
    "filterNonOwnedVehicles", 
    "getOTGVehicleRewardsBonusPacker", 
    "packBonusModelAndTooltipData"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BonusVehiclesRewardView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_REWARD_TYPE", 
    "_setResources", 
    "_setRewards", 
    "viewId"
  ], 
  "bases": [
    "one_time_gift.gui.impl.lobby.awards.branch_reward_view.BranchRewardView"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BonusVehiclesRewardView._setResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BonusVehiclesRewardView"
}

**Additional Topics:** User Interface, Resources and Configuration, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BonusVehiclesRewardView._setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BonusVehiclesRewardView"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BonusVehiclesRewardView.viewId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BonusVehiclesRewardView"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_BranchRewardView__canSelectAnotherBranch", 
    "_BranchRewardView__onSAUpdated", 
    "_BranchRewardView__onShopBtnClick", 
    "_BranchRewardView__onWdrCurrencyChange", 
    "_BranchRewardView__update", 
    "_REWARD_TYPE", 
    "_composeRewards", 
    "_getEvents", 
    "_oneTimeGiftController", 
    "_seniorityAwardsCtrl", 
    "_setResources", 
    "_setRewards", 
    "_sortRewards", 
    "viewId"
  ], 
  "bases": [
    "one_time_gift.gui.impl.lobby.awards.base_reward_view.BaseRewardView"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView._BranchRewardView__canSelectAnotherBranch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView._BranchRewardView__onSAUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView._BranchRewardView__onShopBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView._BranchRewardView__onWdrCurrencyChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView._BranchRewardView__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView._composeRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView._setResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView"
}

**Additional Topics:** User Interface, Resources and Configuration, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView._setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView._sortRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView.viewId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.MainViews

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ADDITIONAL_REWARD", 
    "BRANCH_REWARD", 
    "BRANCH_SELECTION", 
    "COLLECTORS_COMPENSATION_REWARD", 
    "INTRO", 
    "PREMIUM_VEHICLES_REWARD", 
    "WDR_REWARD_COMPENSATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.MainViews._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.MainViews"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Progression and Economy, Resources and Configuration

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.RewardType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ADDITIONAL_REWARD", 
    "BONUS_VEHICLES_REWARD", 
    "BRANCH_REWARD", 
    "COLLECTORS_COMPENSATION_REWARD", 
    "WDR_COMPENSATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.RewardType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.RewardType"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.filterNonOwnedVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleBonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.getOTGVehicleRewardsBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

## Relationships

- one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView - **INHERITS** -> one_time_gift.gui.impl.lobby.awards.base_reward_view.BaseRewardView (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView._setRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView._BranchRewardView__canSelectAnotherBranch (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView._sortRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView._BranchRewardView__onWdrCurrencyChange (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView._composeRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView._BranchRewardView__update (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView._BranchRewardView__onSAUpdated (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView._BranchRewardView__onShopBtnClick (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView._setResources (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView._getEvents (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BranchRewardView.viewId (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.RewardType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.RewardType - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.RewardType._member_type_ (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.MainViews - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.MainViews - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.MainViews._member_type_ (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BonusVehiclesRewardView - **INHERITS** -> one_time_gift.gui.impl.lobby.awards.branch_reward_view.BranchRewardView (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BonusVehiclesRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BonusVehiclesRewardView._setRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BonusVehiclesRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BonusVehiclesRewardView._setResources (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BonusVehiclesRewardView - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.bonus_vehicles_reward.BonusVehiclesRewardView.viewId (Runtime property descriptor)