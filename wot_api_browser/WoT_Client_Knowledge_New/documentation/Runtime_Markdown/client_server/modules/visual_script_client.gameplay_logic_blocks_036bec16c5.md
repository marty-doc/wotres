# visual_script_client.gameplay_logic_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/visual_script_client.gameplay_logic_blocks
- **Objects:** 82
- **Updated:** 2026-12-02 11:23:36

## Objects

### visual_script_client.gameplay_logic_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/visual_script_client/gameplay_logic_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "GSMState", 
    "GameplayLogicMeta", 
    "GameplayStateID", 
    "GameplayStateIDEnum", 
    "IGameplayLogic", 
    "InitParam", 
    "Meta", 
    "OnPrebattleHighlights", 
    "SLOT_TYPE", 
    "VScriptEnum", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "dependencyImporter", 
    "events", 
    "getmembers", 
    "logging", 
    "shared", 
    "state_machine", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.ASPECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.Block

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_getInitParams", 
    "_getSlots", 
    "_makeDataInputSlot", 
    "_makeDataOutputSlot", 
    "_makeEventInputSlot", 
    "_makeEventOutputSlot", 
    "_writeLog", 
    "blockId", 
    "captionText", 
    "isOnFinishScriptCallRequired", 
    "isOnStartScriptCallRequired", 
    "onFinishScript", 
    "onStartScript", 
    "planName", 
    "validate", 
    "validateAllRequired"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### visual_script_client.gameplay_logic_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### visual_script_client.gameplay_logic_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.gameplay_logic_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.gameplay_logic_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### visual_script_client.gameplay_logic_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### visual_script_client.gameplay_logic_blocks.GSMState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_GSMState__gameplayLogic", 
    "captionText", 
    "initParams", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.gameplay_logic_blocks.GameplayLogicMeta", 
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.GSMState.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GSMState"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.gameplay_logic_blocks.GSMState.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GSMState"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.GSMState.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GSMState"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.GSMState.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GSMState"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.GSMState.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GSMState"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.GSMState.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GSMState"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.GSMState.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GSMState"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.GameplayLogicMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.GameplayLogicMeta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GameplayLogicMeta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.GameplayLogicMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GameplayLogicMeta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.GameplayLogicMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GameplayLogicMeta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.GameplayLogicMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GameplayLogicMeta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.GameplayStateID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "ACCOUNT", 
    "ACCOUNT_ENTERING", 
    "ACCOUNT_EXITING", 
    "ACCOUNT_SHOW_GUI", 
    "AVATAR", 
    "AVATAR_ARENA_INFO", 
    "AVATAR_ARENA_LOADED", 
    "AVATAR_ENTERING", 
    "AVATAR_EXITING", 
    "AVATAR_SHOW_GUI", 
    "BATTLE", 
    "BATTLE_REPLAY", 
    "BATTLE_REPLAY_FINISHED", 
    "BATTLE_REPLAY_LOADING", 
    "BATTLE_REPLAY_NEXT", 
    "BATTLE_REPLAY_PLAYING", 
    "BATTLE_REPLAY_REWIND", 
    "BATTLE_REPLAY_STARTING", 
    "BATTLE_REPLAY_VERSION_DIFFERS", 
    "LOGIN", 
    "OFFLINE", 
    "ONLINE", 
    "PREBATTLE", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_LOADING", 
    "SERVER_REPLAY_ENTERING", 
    "SERVER_REPLAY_EXITING", 
    "SYNCHRONIZATION", 
    "WAITING_MAIN_LOOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "indexToName", 
    "nameToIndex", 
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum._vs_collectEnumEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum.indexToName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum.nameToIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.IGameplayLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.addOneshotObserver

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.addStateEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.addStateExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.addStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.goToLoginByDisconnectRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.goToLoginByError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.goToLoginByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.goToLoginByKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.goToLoginByRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.quitFromGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.removeStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.IGameplayLogic.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### visual_script_client.gameplay_logic_blocks.InitParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.Meta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon", 
    "blockModule", 
    "blockName", 
    "initParams", 
    "mode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.Meta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.Meta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.Meta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.Meta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.Meta.blockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.Meta.blockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.Meta.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.Meta.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.Meta"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_OnPrebattleHighlights__onAnimationEnded", 
    "_OnPrebattleHighlights__onAnimationStarted", 
    "_OnPrebattleHighlights__subscribe", 
    "_OnPrebattleHighlights__unsubscribe", 
    "onFinishScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.gameplay_logic_blocks.GameplayLogicMeta"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights._OnPrebattleHighlights__onAnimationEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights"
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights._OnPrebattleHighlights__onAnimationStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights"
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights._OnPrebattleHighlights__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights._OnPrebattleHighlights__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.SLOT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.VScriptEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "slotType", 
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.VScriptEnum._vs_collectEnumEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.VScriptEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.VScriptEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.VScriptEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.VScriptEnum.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.gameplay_logic_blocks.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### visual_script_client.gameplay_logic_blocks.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.gameplay_logic_blocks.getmembers

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- visual_script_client.gameplay_logic_blocks - **IMPORTS** -> typing (Runtime module namespace reference)
- visual_script_client.gameplay_logic_blocks - **IMPORTS** -> frameworks_common.state_machine (Runtime module namespace reference)
- visual_script_client.gameplay_logic_blocks.GameplayLogicMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.GameplayLogicMeta - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.GameplayLogicMeta.blockCategory (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GameplayLogicMeta - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.GameplayLogicMeta.blockColor (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GameplayLogicMeta - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.GameplayLogicMeta.blockAspects (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GameplayLogicMeta - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.GameplayLogicMeta.blockIcon (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- visual_script_client.gameplay_logic_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.Block - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Block - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.IGameplayLogic.quitFromGame (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.IGameplayLogic.stop (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.IGameplayLogic.tick (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.IGameplayLogic.postStateEvent (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.IGameplayLogic.start (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.IGameplayLogic - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.IGameplayLogic.addStateObserver (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GSMState - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.GSMState - **INHERITS** -> visual_script_client.gameplay_logic_blocks.GameplayLogicMeta (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.GSMState - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.GSMState - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.GSMState.onExitState (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GSMState - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.GSMState.onFinishScript (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GSMState - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.GSMState.onEnterState (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GSMState - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.GSMState.captionText (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GSMState - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.GSMState.onStartScript (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GSMState - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.GSMState.isObservingState (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GSMState - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.GSMState.initParams (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GameplayStateID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks - **IMPORTS** -> logging (Runtime module namespace reference)
- visual_script_client.gameplay_logic_blocks.VScriptEnum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.VScriptEnum.slotType (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.VScriptEnum.vs_enum (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.VScriptEnum.vs_name (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.VScriptEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum.vs_name (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum.nameToIndex (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum.indexToName (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum.vs_enum (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.GameplayStateIDEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.InitParam - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.Meta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Meta.blockName (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Meta.mode (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.Meta.initParams (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights - **INHERITS** -> visual_script_client.gameplay_logic_blocks.GameplayLogicMeta (Runtime class __bases__)
- visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights._OnPrebattleHighlights__unsubscribe (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights._OnPrebattleHighlights__onAnimationStarted (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights._OnPrebattleHighlights__onAnimationEnded (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights.onFinishScript (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights - **DECLARES_METHOD** -> visual_script_client.gameplay_logic_blocks.OnPrebattleHighlights._OnPrebattleHighlights__subscribe (Runtime class dictionary)
- visual_script_client.gameplay_logic_blocks - **IMPORTS** -> gui.shared (Runtime module namespace reference)
- visual_script_client.gameplay_logic_blocks - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- visual_script_client.gameplay_logic_blocks - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)