# visual_script_client.battle_hints_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/visual_script_client.battle_hints_blocks
- **Objects:** 91
- **Updated:** 2026-12-02 11:23:35

## Objects

### visual_script_client.battle_hints_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/visual_script_client/battle_hints_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ASPECT", 
    "BaseHintAction", 
    "BaseSelectHint", 
    "Block", 
    "CanShowHint", 
    "HideHint", 
    "HintActionParamsMixin", 
    "HintsMeta", 
    "IBattleSessionProvider", 
    "ReceiverMixin", 
    "RemoveHint", 
    "SLOT_TYPE", 
    "SelectHint", 
    "ShowHint", 
    "absolute_import", 
    "battleHintsModelsMgr", 
    "dependency", 
    "dependencyImporter", 
    "errorVScript", 
    "typing"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.ASPECT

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.BaseHintAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_doAction", 
    "_execute", 
    "_getReceivers"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.battle_hints_common.HintsMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.BaseHintAction._doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller, hintId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseHintAction"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.BaseHintAction._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseHintAction"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.BaseHintAction._getReceivers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseHintAction"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.BaseSelectHint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getModelsManager", 
    "blockAspects", 
    "captionText", 
    "initParams", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.battle_hints_common.HintsMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.BaseSelectHint._getModelsManager

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseSelectHint"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.BaseSelectHint.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseSelectHint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.BaseSelectHint.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseSelectHint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text

### visual_script_client.battle_hints_blocks.BaseSelectHint.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseSelectHint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.BaseSelectHint.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.BaseSelectHint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Security and Validation

### visual_script_client.battle_hints_blocks.Block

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Controls and Input

### visual_script_client.battle_hints_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Controls and Input

### visual_script_client.battle_hints_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### visual_script_client.battle_hints_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text

### visual_script_client.battle_hints_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Security and Validation

### visual_script_client.battle_hints_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Security and Validation

### visual_script_client.battle_hints_blocks.CanShowHint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.battle_hints_common.HintsMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.CanShowHint._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.CanShowHint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.CanShowHint.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.CanShowHint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.HideHint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_doAction"
  ], 
  "bases": [
    "visual_script_client.battle_hints_blocks.ReceiverMixin", 
    "visual_script.battle_hints_common.BaseHintAction"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.HideHint._doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller, hintId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.HideHint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.HintActionParamsMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "RESERVED", 
    "_getParams", 
    "_prepareParams", 
    "initParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.HintActionParamsMixin._getParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.HintActionParamsMixin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.HintActionParamsMixin._prepareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramsString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.HintActionParamsMixin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.HintActionParamsMixin.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.HintActionParamsMixin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.HintsMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.HintsMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.HintsMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.HintsMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.HintsMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.HintsMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.HintsMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Controls and Input, Social Features and Communication

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Security and Validation, Vehicles

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Replays and Battle Recording

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Vehicles

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Visual Effects, Equipment and Consumables, Vehicles

### visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Client-Server Communication, Equipment and Consumables, Vehicles

### visual_script_client.battle_hints_blocks.ReceiverMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getReceivers", 
    "blockAspects"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.ReceiverMixin._getReceivers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.ReceiverMixin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.ReceiverMixin.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.ReceiverMixin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.RemoveHint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_doAction"
  ], 
  "bases": [
    "visual_script_client.battle_hints_blocks.ReceiverMixin", 
    "visual_script.battle_hints_common.BaseHintAction"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.RemoveHint._doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller, hintId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.RemoveHint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.SLOT_TYPE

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.SelectHint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getModelsManager", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.battle_hints_common.BaseSelectHint"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.SelectHint._getModelsManager

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.SelectHint"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.SelectHint.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.SelectHint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.ShowHint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "RESERVED", 
    "_doAction"
  ], 
  "bases": [
    "visual_script_client.battle_hints_blocks.ReceiverMixin", 
    "visual_script.battle_hints_common.HintActionParamsMixin", 
    "visual_script.battle_hints_common.BaseHintAction"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.ShowHint._doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller, hintId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hints_blocks.ShowHint"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hints_blocks.errorVScript

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (owner, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

## Relationships

- visual_script_client.battle_hints_blocks.HideHint - **INHERITS** -> visual_script_client.battle_hints_blocks.ReceiverMixin (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.HideHint - **INHERITS** -> visual_script.battle_hints_common.BaseHintAction (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.HideHint - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.HideHint._doAction (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.RemoveHint - **INHERITS** -> visual_script_client.battle_hints_blocks.ReceiverMixin (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.RemoveHint - **INHERITS** -> visual_script.battle_hints_common.BaseHintAction (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.RemoveHint - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.RemoveHint._doAction (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.HintActionParamsMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.HintActionParamsMixin - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.HintActionParamsMixin._getParams (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.HintActionParamsMixin - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.HintActionParamsMixin._prepareParams (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.HintActionParamsMixin - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.HintActionParamsMixin.initParams (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.HintsMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.HintsMeta - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.HintsMeta.blockCategory (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.HintsMeta - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.HintsMeta.blockColor (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.HintsMeta - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.HintsMeta.blockIcon (Runtime class dictionary)
- visual_script_client.battle_hints_blocks - **IMPORTS** -> hints.battle.manager (Runtime module namespace reference)
- visual_script_client.battle_hints_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.Block - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.Block - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.SelectHint - **INHERITS** -> visual_script.battle_hints_common.BaseSelectHint (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.SelectHint - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.SelectHint.blockAspects (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.SelectHint - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.SelectHint._getModelsManager (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseHintAction - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.BaseHintAction - **INHERITS** -> visual_script.battle_hints_common.HintsMeta (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.BaseHintAction - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.BaseHintAction._doAction (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseHintAction - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.BaseHintAction._execute (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseHintAction - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.BaseHintAction._getReceivers (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.ShowHint - **INHERITS** -> visual_script_client.battle_hints_blocks.ReceiverMixin (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.ShowHint - **INHERITS** -> visual_script.battle_hints_common.HintActionParamsMixin (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.ShowHint - **INHERITS** -> visual_script.battle_hints_common.BaseHintAction (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.ShowHint - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.ShowHint._doAction (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseSelectHint - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.BaseSelectHint - **INHERITS** -> visual_script.battle_hints_common.HintsMeta (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.BaseSelectHint - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.BaseSelectHint.validate (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseSelectHint - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.BaseSelectHint.blockAspects (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseSelectHint - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.BaseSelectHint.captionText (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseSelectHint - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.BaseSelectHint.initParams (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.BaseSelectHint - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.BaseSelectHint._getModelsManager (Runtime class dictionary)
- visual_script_client.battle_hints_blocks - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- visual_script_client.battle_hints_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.ReceiverMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.ReceiverMixin - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.ReceiverMixin.blockAspects (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.ReceiverMixin - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.ReceiverMixin._getReceivers (Runtime class dictionary)
- visual_script_client.battle_hints_blocks - **IMPORTS** -> typing (Runtime module namespace reference)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_PROPERTY** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.dynamic (Runtime property descriptor)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_PROPERTY** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.battleCache (Runtime property descriptor)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_PROPERTY** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.start (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.exit (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_PROPERTY** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.stop (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_PROPERTY** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.shared (Runtime property descriptor)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_PROPERTY** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.invitations (Runtime property descriptor)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.getCtx (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.CanShowHint - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.CanShowHint - **INHERITS** -> visual_script.battle_hints_common.HintsMeta (Runtime class __bases__)
- visual_script_client.battle_hints_blocks.CanShowHint - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.CanShowHint.blockAspects (Runtime class dictionary)
- visual_script_client.battle_hints_blocks.CanShowHint - **DECLARES_METHOD** -> visual_script_client.battle_hints_blocks.CanShowHint._execute (Runtime class dictionary)