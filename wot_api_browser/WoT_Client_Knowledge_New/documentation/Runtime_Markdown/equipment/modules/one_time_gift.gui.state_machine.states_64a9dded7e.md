# one_time_gift.gui.state_machine.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift.gui.state_machine.states
- **Objects:** 87
- **Updated:** 2026-12-02 11:22:16

## Objects

### one_time_gift.gui.state_machine.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/gui/state_machine/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "AdditionalRewardsState", 
    "BranchListType", 
    "BranchSelectionBaseState", 
    "BranchSelectionRootState", 
    "CollectorsCompensationRewardState", 
    "ConditionTransition", 
    "EnteredState", 
    "ErrorState", 
    "FullBranchRewardState", 
    "FullBranchSelectionState", 
    "InfoState", 
    "IntroBaseState", 
    "IntroState", 
    "NewbieBranchRewardState", 
    "NewbieBranchSelectionEmptyState", 
    "NewbieBranchSelectionState", 
    "OTGEvent", 
    "OTGStateID", 
    "RootState", 
    "RouterState", 
    "State", 
    "StateEvent", 
    "StateFlags", 
    "StringEvent", 
    "StringEventTransition", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "helpers", 
    "logging", 
    "otg_event_dispatcher", 
    "otg_processors", 
    "partial", 
    "pushOTGErrorNotificationFromCode", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.AdditionalRewardsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_AdditionalRewardsState__onRewardsReceived", 
    "_AdditionalRewardsState__showFullAdditionalRewards", 
    "_Node__counter", 
    "_onEntered"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.state_machine.states.AdditionalRewardsState._AdditionalRewardsState__onRewardsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.AdditionalRewardsState"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.state_machine.states.AdditionalRewardsState._AdditionalRewardsState__showFullAdditionalRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.AdditionalRewardsState"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.state_machine.states.AdditionalRewardsState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.AdditionalRewardsState"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.state_machine.states.BranchListType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "NEWBIE", 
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

### one_time_gift.gui.state_machine.states.BranchListType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.BranchListType"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.BranchSelectionBaseState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_onEntered", 
    "allVehiclesPurchased", 
    "branchListType", 
    "configure", 
    "stateID"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.BranchSelectionBaseState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.BranchSelectionBaseState"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.BranchSelectionBaseState.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onInfoClickTarget, onConfirmTarget, onCancelTarget)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.BranchSelectionBaseState"
}

**Additional Topics:** User Interface, Resources and Configuration

### one_time_gift.gui.state_machine.states.BranchSelectionRootState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_Node__counter", 
    "configure", 
    "full", 
    "history"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.BranchSelectionRootState.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, infoState, rewardBranchNewbie, rewardBranchFull, rewardAdditional)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.BranchSelectionRootState"
}

**Additional Topics:** User Interface, Resources and Configuration

### one_time_gift.gui.state_machine.states.BranchSelectionRootState.full

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.state_machine.states.BranchSelectionRootState"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.BranchSelectionRootState.history

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.state_machine.states.BranchSelectionRootState"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.CollectorsCompensationRewardState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "_onEntered"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.state_machine.states.CollectorsCompensationRewardState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.CollectorsCompensationRewardState"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.state_machine.states.ConditionTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ConditionTransition__condition", 
    "_ConditionTransition__invert", 
    "_Node__counter", 
    "clear", 
    "execute"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.BaseTransition"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.ConditionTransition.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.ConditionTransition"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.ConditionTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.ConditionTransition"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.EnteredState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Node__counter", 
    "configure", 
    "error", 
    "intro", 
    "rewardAdditional"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.EnteredState.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, root)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.EnteredState"
}

**Additional Topics:** User Interface, Resources and Configuration

### one_time_gift.gui.state_machine.states.EnteredState.error

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.state_machine.states.EnteredState"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.EnteredState.intro

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.state_machine.states.EnteredState"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.EnteredState.rewardAdditional

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.state_machine.states.EnteredState"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.state_machine.states.ErrorState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "_onEntered"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.ErrorState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.ErrorState"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.FullBranchRewardState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "_onEntered"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.state_machine.states.FullBranchRewardState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.FullBranchRewardState"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.state_machine.states.FullBranchSelectionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter", 
    "branchListType", 
    "stateID"
  ], 
  "bases": [
    "one_time_gift.gui.state_machine.states.BranchSelectionBaseState"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.InfoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_Node__counter", 
    "stateID"
  ], 
  "bases": [
    "one_time_gift.gui.state_machine.states.IntroBaseState"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.IntroBaseState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_onEntered", 
    "showAnimation", 
    "stateID"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.IntroBaseState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.IntroBaseState"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.IntroState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter", 
    "showAnimation", 
    "stateID"
  ], 
  "bases": [
    "one_time_gift.gui.state_machine.states.IntroBaseState"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.NewbieBranchRewardState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "_onEntered"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.state_machine.states.NewbieBranchRewardState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.NewbieBranchRewardState"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.state_machine.states.NewbieBranchSelectionEmptyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "allVehiclesPurchased", 
    "branchListType", 
    "stateID"
  ], 
  "bases": [
    "one_time_gift.gui.state_machine.states.BranchSelectionBaseState"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.NewbieBranchSelectionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter", 
    "branchListType", 
    "stateID"
  ], 
  "bases": [
    "one_time_gift.gui.state_machine.states.BranchSelectionBaseState"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.OTGEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CONFIRM", 
    "ENTRY_POINT_CLICK", 
    "ERROR", 
    "INFO_CLICK", 
    "INTRO_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.state_machine.states.OTGStateID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ENTERED", 
    "ENTERED_INITIAL", 
    "ERROR", 
    "FINAL", 
    "INFO", 
    "INTRO", 
    "REWARD_ADDITIONAL", 
    "REWARD_BRANCH_FULL", 
    "REWARD_BRANCH_NEWBIE", 
    "REWARD_COLLECTOR", 
    "ROOT", 
    "ROOT_START", 
    "ROOT_WAIT", 
    "SELECTION", 
    "SELECTION_EMPTY", 
    "SELECTION_FULL", 
    "SELECTION_HISTORY", 
    "SELECTION_INITIAL", 
    "SELECTION_NEWBIE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.RootState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_Node__counter", 
    "_onEntered", 
    "configure", 
    "wait"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.RootState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.RootState"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.RootState.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.RootState"
}

**Additional Topics:** User Interface, Resources and Configuration

### one_time_gift.gui.state_machine.states.RootState.wait

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.state_machine.states.RootState"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.RouterState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter", 
    "_onEntered"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.RouterState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.RouterState"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_Node__counter", 
    "_State__descendantsCache", 
    "_State__flags", 
    "_State__isEntered", 
    "_State__stateID", 
    "_onEntered", 
    "_onExited", 
    "addChild", 
    "addChildState", 
    "addTransition", 
    "clear", 
    "configure", 
    "enter", 
    "exit", 
    "getChildrenStates", 
    "getEnteredChildrenStates", 
    "getFlags", 
    "getHistoryStates", 
    "getInitial", 
    "getMachine", 
    "getRecursiveChildrenStates", 
    "getStateID", 
    "getTransitions", 
    "isAtomic", 
    "isCompound", 
    "isEntered", 
    "isFinal", 
    "isHistory", 
    "isInitial", 
    "isMachine", 
    "isParallel", 
    "isSingular", 
    "removeChild", 
    "removeChildState", 
    "removeTransition"
  ], 
  "bases": [
    "frameworks_common.state_machine.node.Node"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.addChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.addTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface, Resources and Configuration

### one_time_gift.gui.state_machine.states.State.enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.getChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.getEnteredChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.getFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.getHistoryStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.getInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.getRecursiveChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.getTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.isAtomic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.isEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.isFinal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.isHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.isMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.isParallel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.isSingular

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.removeChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.removeChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.State.removeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.State"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.StateEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_StateEvent__arguments", 
    "getArgument"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.state_machine.states.StateEvent.getArgument

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.StateEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.state_machine.states.StateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.StringEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_StringEvent__token", 
    "token"
  ], 
  "bases": [
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.state_machine.states.StringEvent.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.state_machine.states.StringEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.state_machine.states.StringEventTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_Node__counter", 
    "_StringEventTransition__token", 
    "execute"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.BaseTransition"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.state_machine.states.StringEventTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.states.StringEventTransition"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.state_machine.states._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### one_time_gift.gui.state_machine.states.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.state_machine.states.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.states.pushOTGErrorNotificationFromCode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (errStr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- one_time_gift.gui.state_machine.states.StringEventTransition - **INHERITS** -> frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.StringEventTransition - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.StringEventTransition.execute (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.InfoState - **INHERITS** -> one_time_gift.gui.state_machine.states.IntroBaseState (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.ErrorState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.ErrorState - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.ErrorState._onEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.ConditionTransition - **INHERITS** -> frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.ConditionTransition - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.ConditionTransition.clear (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.ConditionTransition - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.ConditionTransition.execute (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.EnteredState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.EnteredState - **DECLARES_PROPERTY** -> one_time_gift.gui.state_machine.states.EnteredState.rewardAdditional (Runtime property descriptor)
- one_time_gift.gui.state_machine.states.EnteredState - **DECLARES_PROPERTY** -> one_time_gift.gui.state_machine.states.EnteredState.intro (Runtime property descriptor)
- one_time_gift.gui.state_machine.states.EnteredState - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.EnteredState.configure (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.EnteredState - **DECLARES_PROPERTY** -> one_time_gift.gui.state_machine.states.EnteredState.error (Runtime property descriptor)
- one_time_gift.gui.state_machine.states.IntroState - **INHERITS** -> one_time_gift.gui.state_machine.states.IntroBaseState (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.NewbieBranchRewardState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.NewbieBranchRewardState - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.NewbieBranchRewardState._onEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.FullBranchSelectionState - **INHERITS** -> one_time_gift.gui.state_machine.states.BranchSelectionBaseState (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.OTGStateID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.StateEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.StateEvent - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.StateEvent.getArgument (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **INHERITS** -> frameworks_common.state_machine.node.Node (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.getMachine (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.isMachine (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.addChild (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.getTransitions (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.isSingular (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.getEnteredChildrenStates (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State._onExited (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.isInitial (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.getRecursiveChildrenStates (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.getHistoryStates (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.isParallel (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.removeTransition (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.isEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.isCompound (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.exit (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.addChildState (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.isHistory (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.isAtomic (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.configure (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.getInitial (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.removeChildState (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.addTransition (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.clear (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.isFinal (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.getChildrenStates (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.removeChild (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.getStateID (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.enter (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State.getFlags (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.State._onEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.BranchSelectionBaseState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.BranchSelectionBaseState - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.BranchSelectionBaseState.configure (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.BranchSelectionBaseState - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.BranchSelectionBaseState._onEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.states - **IMPORTS** -> one_time_gift.gui.shared.event_dispatcher (Runtime module namespace reference)
- one_time_gift.gui.state_machine.states.StringEvent - **INHERITS** -> frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.StringEvent - **DECLARES_PROPERTY** -> one_time_gift.gui.state_machine.states.StringEvent.token (Runtime property descriptor)
- one_time_gift.gui.state_machine.states.NewbieBranchSelectionState - **INHERITS** -> one_time_gift.gui.state_machine.states.BranchSelectionBaseState (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.BranchListType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.BranchListType - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.BranchListType._member_type_ (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.BranchSelectionRootState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.BranchSelectionRootState - **DECLARES_PROPERTY** -> one_time_gift.gui.state_machine.states.BranchSelectionRootState.full (Runtime property descriptor)
- one_time_gift.gui.state_machine.states.BranchSelectionRootState - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.BranchSelectionRootState.configure (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.BranchSelectionRootState - **DECLARES_PROPERTY** -> one_time_gift.gui.state_machine.states.BranchSelectionRootState.history (Runtime property descriptor)
- one_time_gift.gui.state_machine.states - **IMPORTS** -> one_time_gift.gui.shared.processors (Runtime module namespace reference)
- one_time_gift.gui.state_machine.states.CollectorsCompensationRewardState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.CollectorsCompensationRewardState - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.CollectorsCompensationRewardState._onEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.RouterState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.RouterState - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.RouterState._onEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.states - **IMPORTS** -> logging (Runtime module namespace reference)
- one_time_gift.gui.state_machine.states.NewbieBranchSelectionEmptyState - **INHERITS** -> one_time_gift.gui.state_machine.states.BranchSelectionBaseState (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.FullBranchRewardState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.FullBranchRewardState - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.FullBranchRewardState._onEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.states - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- one_time_gift.gui.state_machine.states - **IMPORTS** -> one_time_gift.gui.state_machine.state_helpers (Runtime module namespace reference)
- one_time_gift.gui.state_machine.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.RootState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.RootState - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.RootState.configure (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.RootState - **DECLARES_PROPERTY** -> one_time_gift.gui.state_machine.states.RootState.wait (Runtime property descriptor)
- one_time_gift.gui.state_machine.states.RootState - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.RootState._onEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.states - **IMPORTS** -> typing (Runtime module namespace reference)
- one_time_gift.gui.state_machine.states.AdditionalRewardsState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.AdditionalRewardsState - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.AdditionalRewardsState._AdditionalRewardsState__showFullAdditionalRewards (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.AdditionalRewardsState - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.AdditionalRewardsState._AdditionalRewardsState__onRewardsReceived (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.AdditionalRewardsState - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.AdditionalRewardsState._onEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.OTGEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.IntroBaseState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.IntroBaseState - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.states.IntroBaseState._onEntered (Runtime class dictionary)