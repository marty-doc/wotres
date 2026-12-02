# visual_script_client.battle_hud_block

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/visual_script_client.battle_hud_block
- **Objects:** 87
- **Updated:** 2026-12-02 11:23:35

## Objects

### visual_script_client.battle_hud_block

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/visual_script_client/battle_hud_block.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ASPECT", 
    "BattleHUDEventMeta", 
    "BattleHUDMeta", 
    "BigWorld", 
    "Block", 
    "IBattleSessionProvider", 
    "Math", 
    "Meta", 
    "OnShowMessage", 
    "SLOT_TYPE", 
    "ShowVehicleErrorMessage", 
    "absolute_import", 
    "dependency", 
    "dependencyImporter", 
    "errorVScript", 
    "helpers"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.ASPECT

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

### visual_script_client.battle_hud_block.BattleHUDEventMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "blockIcon"
  ], 
  "bases": [
    "visual_script_client.battle_hud_block.BattleHUDMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### visual_script_client.battle_hud_block.BattleHUDEventMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.BattleHUDEventMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### visual_script_client.battle_hud_block.BattleHUDMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_avatar", 
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.BattleHUDMeta._avatar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.BattleHUDMeta"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### visual_script_client.battle_hud_block.BattleHUDMeta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.BattleHUDMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.BattleHUDMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.BattleHUDMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.BattleHUDMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.BattleHUDMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.BattleHUDMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.BattleHUDMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.Block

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

### visual_script_client.battle_hud_block.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Controls and Input

### visual_script_client.battle_hud_block.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Controls and Input

### visual_script_client.battle_hud_block.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### visual_script_client.battle_hud_block.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text

### visual_script_client.battle_hud_block.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Security and Validation

### visual_script_client.battle_hud_block.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Security and Validation

### visual_script_client.battle_hud_block.IBattleSessionProvider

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

### visual_script_client.battle_hud_block.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables

### visual_script_client.battle_hud_block.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Equipment and Consumables

### visual_script_client.battle_hud_block.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### visual_script_client.battle_hud_block.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Controls and Input, Social Features and Communication

### visual_script_client.battle_hud_block.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Security and Validation, Vehicles

### visual_script_client.battle_hud_block.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Replays and Battle Recording

### visual_script_client.battle_hud_block.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Equipment and Consumables

### visual_script_client.battle_hud_block.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Equipment and Consumables

### visual_script_client.battle_hud_block.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Equipment and Consumables

### visual_script_client.battle_hud_block.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### visual_script_client.battle_hud_block.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### visual_script_client.battle_hud_block.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Vehicles

### visual_script_client.battle_hud_block.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### visual_script_client.battle_hud_block.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### visual_script_client.battle_hud_block.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### visual_script_client.battle_hud_block.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### visual_script_client.battle_hud_block.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### visual_script_client.battle_hud_block.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Visual Effects, Equipment and Consumables, Vehicles

### visual_script_client.battle_hud_block.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Client-Server Communication, Equipment and Consumables, Vehicles

### visual_script_client.battle_hud_block.Meta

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.Meta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Meta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.Meta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Meta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.Meta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Meta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.Meta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Meta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.Meta.blockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Meta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.Meta.blockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Meta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.Meta.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Meta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.Meta.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.Meta"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.OnShowMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_OnShowMessage__onShowPlayerMessageByCode", 
    "_OnShowMessage__onShowPlayerMessageByKey", 
    "_OnShowMessage__onShowVehicleErrorByKey", 
    "_OnShowMessage__onShowVehicleMessageByCode", 
    "_OnShowMessage__onShowVehicleMessageByKey", 
    "active", 
    "onFinishScript", 
    "onStartScript", 
    "validate"
  ], 
  "bases": [
    "visual_script_client.battle_hud_block.BattleHUDEventMeta", 
    "visual_script.block.Block"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowPlayerMessageByCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, postfix, targetID, attackerID, equipmentID, ignoreMessages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowPlayerMessageByKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowVehicleErrorByKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowVehicleMessageByCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, postfix, entityID, extra, equipmentID, ignoreMessages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowVehicleMessageByKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### visual_script_client.battle_hud_block.OnShowMessage.active

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.OnShowMessage.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.OnShowMessage.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.OnShowMessage.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Security and Validation

### visual_script_client.battle_hud_block.SLOT_TYPE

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

### visual_script_client.battle_hud_block.ShowVehicleErrorMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.battle_hud_block.BattleHUDEventMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### visual_script_client.battle_hud_block.ShowVehicleErrorMessage._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.battle_hud_block.ShowVehicleErrorMessage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### visual_script_client.battle_hud_block.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.battle_hud_block.errorVScript

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (owner, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

## Relationships

- visual_script_client.battle_hud_block - **IMPORTS** -> Math (Runtime module namespace reference)
- visual_script_client.battle_hud_block.BattleHUDMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.battle_hud_block.BattleHUDMeta - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.BattleHUDMeta.blockCategory (Runtime class dictionary)
- visual_script_client.battle_hud_block.BattleHUDMeta - **DECLARES_PROPERTY** -> visual_script_client.battle_hud_block.BattleHUDMeta._avatar (Runtime property descriptor)
- visual_script_client.battle_hud_block.BattleHUDMeta - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.BattleHUDMeta.blockColor (Runtime class dictionary)
- visual_script_client.battle_hud_block.BattleHUDMeta - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.BattleHUDMeta.blockAspects (Runtime class dictionary)
- visual_script_client.battle_hud_block.BattleHUDMeta - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.BattleHUDMeta.blockIcon (Runtime class dictionary)
- visual_script_client.battle_hud_block.BattleHUDEventMeta - **INHERITS** -> visual_script_client.battle_hud_block.BattleHUDMeta (Runtime class __bases__)
- visual_script_client.battle_hud_block.BattleHUDEventMeta - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.BattleHUDEventMeta.blockIcon (Runtime class dictionary)
- visual_script_client.battle_hud_block.ShowVehicleErrorMessage - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.battle_hud_block.ShowVehicleErrorMessage - **INHERITS** -> visual_script_client.battle_hud_block.BattleHUDEventMeta (Runtime class __bases__)
- visual_script_client.battle_hud_block.ShowVehicleErrorMessage - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.ShowVehicleErrorMessage._execute (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage - **INHERITS** -> visual_script_client.battle_hud_block.BattleHUDEventMeta (Runtime class __bases__)
- visual_script_client.battle_hud_block.OnShowMessage - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.battle_hud_block.OnShowMessage - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowVehicleMessageByCode (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowPlayerMessageByCode (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.OnShowMessage.onStartScript (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage - **DECLARES_PROPERTY** -> visual_script_client.battle_hud_block.OnShowMessage.active (Runtime property descriptor)
- visual_script_client.battle_hud_block.OnShowMessage - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowPlayerMessageByKey (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.OnShowMessage.onFinishScript (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowVehicleMessageByKey (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.OnShowMessage.validate (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowVehicleErrorByKey (Runtime class dictionary)
- visual_script_client.battle_hud_block - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- visual_script_client.battle_hud_block.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hud_block.Meta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hud_block.Meta - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Meta.blockCategory (Runtime class dictionary)
- visual_script_client.battle_hud_block.Meta - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Meta.blockName (Runtime class dictionary)
- visual_script_client.battle_hud_block.Meta - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Meta.blockIcon (Runtime class dictionary)
- visual_script_client.battle_hud_block.Meta - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Meta.blockAspects (Runtime class dictionary)
- visual_script_client.battle_hud_block.Meta - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Meta.mode (Runtime class dictionary)
- visual_script_client.battle_hud_block.Meta - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Meta.blockColor (Runtime class dictionary)
- visual_script_client.battle_hud_block.Meta - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Meta.blockModule (Runtime class dictionary)
- visual_script_client.battle_hud_block.Meta - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Meta.initParams (Runtime class dictionary)
- visual_script_client.battle_hud_block - **IMPORTS** -> helpers (Runtime module namespace reference)
- visual_script_client.battle_hud_block - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- visual_script_client.battle_hud_block.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_PROPERTY** -> visual_script_client.battle_hud_block.IBattleSessionProvider.dynamic (Runtime property descriptor)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_PROPERTY** -> visual_script_client.battle_hud_block.IBattleSessionProvider.battleCache (Runtime property descriptor)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_PROPERTY** -> visual_script_client.battle_hud_block.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.start (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.exit (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_PROPERTY** -> visual_script_client.battle_hud_block.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.stop (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_PROPERTY** -> visual_script_client.battle_hud_block.IBattleSessionProvider.shared (Runtime property descriptor)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_PROPERTY** -> visual_script_client.battle_hud_block.IBattleSessionProvider.invitations (Runtime property descriptor)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.getCtx (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.battle_hud_block.Block - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Block._getInitParams (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Block.onStartScript (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Block.blockId (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Block.validate (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Block._writeLog (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Block.planName (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Block._getSlots (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block - **DECLARES_METHOD** -> visual_script_client.battle_hud_block.Block.captionText (Runtime class dictionary)