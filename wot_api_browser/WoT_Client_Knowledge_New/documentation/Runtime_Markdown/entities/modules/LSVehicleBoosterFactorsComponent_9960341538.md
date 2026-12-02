# LSVehicleBoosterFactorsComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LSVehicleBoosterFactorsComponent
- **Objects:** 54
- **Updated:** 2026-12-02 10:56:57

## Objects

### LSVehicleBoosterFactorsComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSVehicleBoosterFactorsComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "LSVehicleBoosterFactorsComponent", 
    "absolute_import", 
    "applyBoosterFactors", 
    "dependency", 
    "getFactorsDiff"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, BigWorld Engine, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider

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

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Damage and Destruction, User Interface

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Social Features and Communication

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Controls and Input

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Security and Validation

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Replays and Battle Recording

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Client-Server Communication, User Interface

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Damage and Destruction, User Interface

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Visual Effects, User Interface

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_onAvatarReady", 
    "applyFactors", 
    "guiSessionProvider", 
    "lsBattleGuiCtrl", 
    "set_factors"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent.applyFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, factorName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent.lsBattleGuiCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent.set_factors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.applyBoosterFactors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, factorName, factors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleBoosterFactorsComponent.getFactorsDiff

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (factors1, factors2)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- LSVehicleBoosterFactorsComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleBoosterFactorsComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleBoosterFactorsComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleBoosterFactorsComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleBoosterFactorsComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- LSVehicleBoosterFactorsComponent.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- LSVehicleBoosterFactorsComponent.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.start (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent.applyFactors (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent - **DECLARES_METHOD** -> LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent.set_factors (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent - **DECLARES_PROPERTY** -> LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent.lsBattleGuiCtrl (Runtime property descriptor)