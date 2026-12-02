# gui.battle_pass.state_machine.machine

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_pass.state_machine.machine
- **Objects:** 58
- **Updated:** 2026-12-02 11:04:25

## Objects

### gui.battle_pass.state_machine.machine

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_pass/state_machine/machine.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BattlePassStateMachine", 
    "ConditionTransition", 
    "StateMachine", 
    "_logger", 
    "absolute_import", 
    "isProgressionComplete", 
    "lockNotificationManager", 
    "logging", 
    "packToken", 
    "states", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.BattlePassStateMachine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_BattlePassStateMachine__chapterStyle", 
    "_BattlePassStateMachine__data", 
    "_BattlePassStateMachine__hasAnyReward", 
    "_BattlePassStateMachine__hasChoiceOption", 
    "_BattlePassStateMachine__hasStyleReward", 
    "_BattlePassStateMachine__hasVideo", 
    "_BattlePassStateMachine__manualFlow", 
    "_BattlePassStateMachine__packageRewards", 
    "_BattlePassStateMachine__rewards", 
    "_BattlePassStateMachine__rewardsToChoose", 
    "_BattlePassStateMachine__starterPack", 
    "_Node__counter", 
    "choice", 
    "clearChapterStyle", 
    "clearManualFlow", 
    "clearSelf", 
    "configure", 
    "extendRewards", 
    "getChosenStyleChapter", 
    "getLeftRewardsCount", 
    "getRewardsData", 
    "getRewardsToChoose", 
    "hasActiveFlow", 
    "hasRewardToChoose", 
    "lobby", 
    "post", 
    "removeRewardToChoose", 
    "reward", 
    "saveRewards", 
    "setChapterForStyle", 
    "setManualFlow", 
    "stop", 
    "video"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.BattlePassStateMachine._BattlePassStateMachine__hasAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.machine.BattlePassStateMachine._BattlePassStateMachine__hasChoiceOption

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.BattlePassStateMachine._BattlePassStateMachine__hasStyleReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.machine.BattlePassStateMachine._BattlePassStateMachine__hasVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.choice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.clearChapterStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.clearManualFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.clearSelf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.extendRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.getChosenStyleChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.getLeftRewardsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.getRewardsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.getRewardsToChoose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.hasActiveFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.hasRewardToChoose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.lobby

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.post

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.removeRewardToChoose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, isTaken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.reward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.saveRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.setChapterForStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.setManualFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.video

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.ConditionTransition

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.ConditionTransition.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.ConditionTransition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.ConditionTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.ConditionTransition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.StateMachine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_StateMachine__acollect", 
    "_StateMachine__collect", 
    "_StateMachine__dcollect", 
    "_StateMachine__enter", 
    "_StateMachine__execute", 
    "_StateMachine__exit", 
    "_StateMachine__history", 
    "_StateMachine__isRunning", 
    "_StateMachine__notify", 
    "_StateMachine__observers", 
    "_StateMachine__pcollect", 
    "_StateMachine__restore", 
    "_StateMachine__select", 
    "_StateMachine__tick", 
    "_entered", 
    "_process", 
    "addState", 
    "connect", 
    "disconnect", 
    "getStateByID", 
    "isMachine", 
    "isRunning", 
    "isStateEntered", 
    "post", 
    "removeState", 
    "start", 
    "stop"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.StateMachine._StateMachine__acollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, root, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.StateMachine._StateMachine__collect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transition, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.StateMachine._StateMachine__dcollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.StateMachine._StateMachine__enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.StateMachine._StateMachine__execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, states, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.StateMachine._StateMachine__exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.StateMachine._StateMachine__notify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, states, flag, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_pass.state_machine.machine.StateMachine._StateMachine__pcollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.StateMachine._StateMachine__restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.machine.StateMachine._StateMachine__select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.StateMachine._StateMachine__tick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_pass.state_machine.machine.StateMachine._process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_pass.state_machine.machine.StateMachine.addState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.StateMachine.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.StateMachine.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.StateMachine.getStateByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.StateMachine.isMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.StateMachine.isRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.StateMachine.isStateEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.StateMachine.post

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.StateMachine.removeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.StateMachine.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine.StateMachine.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.machine._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_pass.state_machine.machine.isProgressionComplete

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.machine.lockNotificationManager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_pass.state_machine.machine.packToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.battle_pass.state_machine.machine - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_pass.state_machine.machine.ConditionTransition - **INHERITS** -> frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- gui.battle_pass.state_machine.machine.ConditionTransition - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.ConditionTransition.clear (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.ConditionTransition - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.ConditionTransition.execute (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.battle_pass.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.StateMachine.removeState (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.StateMachine.isMachine (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.StateMachine.stop (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.StateMachine._StateMachine__acollect (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.StateMachine._StateMachine__restore (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.StateMachine.connect (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.StateMachine._StateMachine__notify (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.StateMachine._StateMachine__exit (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.StateMachine.disconnect (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.StateMachine.post (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.StateMachine._StateMachine__select (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.StateMachine.getStateByID (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.StateMachine.addState (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.StateMachine._StateMachine__dcollect (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.StateMachine._process (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.StateMachine._StateMachine__collect (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.StateMachine.start (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.StateMachine._StateMachine__pcollect (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.StateMachine._StateMachine__execute (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.StateMachine.isStateEntered (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.StateMachine._StateMachine__enter (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.StateMachine.isRunning (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.StateMachine._StateMachine__tick (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **INHERITS** -> frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine.configure (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine._BattlePassStateMachine__hasStyleReward (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine._BattlePassStateMachine__hasChoiceOption (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine.getChosenStyleChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine.saveRewards (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine.stop (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine.clearManualFlow (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine.getRewardsData (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine.choice (Runtime property descriptor)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine.video (Runtime property descriptor)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine.post (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine.clearSelf (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine.removeRewardToChoose (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine.getLeftRewardsCount (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine._BattlePassStateMachine__hasVideo (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine._BattlePassStateMachine__hasAnyReward (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine.setChapterForStyle (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine.hasActiveFlow (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine.hasRewardToChoose (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine.extendRewards (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine.getRewardsToChoose (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine.lobby (Runtime property descriptor)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine.setManualFlow (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_METHOD** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine.clearChapterStyle (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.machine.BattlePassStateMachine.reward (Runtime property descriptor)
- gui.battle_pass.state_machine.machine - **IMPORTS** -> gui.battle_pass.state_machine.states (Runtime module namespace reference)
- gui.battle_pass.state_machine.machine - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_pass.state_machine.machine - **IMPORTS** -> typing (Runtime module namespace reference)