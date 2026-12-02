# LSWaveProgressComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LSWaveProgressComponent
- **Objects:** 56
- **Updated:** 2026-12-02 10:56:58

## Objects

### LSWaveProgressComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSWaveProgressComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "LSWaveProgressComponent", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSWaveProgressComponent.BATTLE_CTRL_ID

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### LSWaveProgressComponent.DynamicScriptComponent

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

**Additional Topics:** Equipment and Consumables, User Interface

### LSWaveProgressComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSWaveProgressComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSWaveProgressComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSWaveProgressComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSWaveProgressComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSWaveProgressComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSWaveProgressComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSWaveProgressComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSWaveProgressComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### LSWaveProgressComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSWaveProgressComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSWaveProgressComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### LSWaveProgressComponent.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### LSWaveProgressComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### LSWaveProgressComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### LSWaveProgressComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### LSWaveProgressComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### LSWaveProgressComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### LSWaveProgressComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### LSWaveProgressComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### LSWaveProgressComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### LSWaveProgressComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### LSWaveProgressComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### LSWaveProgressComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### LSWaveProgressComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### LSWaveProgressComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### LSWaveProgressComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### LSWaveProgressComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### LSWaveProgressComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### LSWaveProgressComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### LSWaveProgressComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### LSWaveProgressComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### LSWaveProgressComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### LSWaveProgressComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### LSWaveProgressComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### LSWaveProgressComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSWaveProgressComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### LSWaveProgressComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### LSWaveProgressComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### LSWaveProgressComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSWaveProgressComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### LSWaveProgressComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSWaveProgressComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### LSWaveProgressComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSWaveProgressComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### LSWaveProgressComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSWaveProgressComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### LSWaveProgressComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### LSWaveProgressComponent.LSWaveProgressComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_onAvatarReady", 
    "guiSessionProvider", 
    "lsBattleGuiCtrl", 
    "set_convoyDistanceIndicator", 
    "set_convoyHealth", 
    "set_convoyStatus", 
    "set_enemiesInfo", 
    "set_enemiesStatus", 
    "set_healthBreakpoints"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSWaveProgressComponent.LSWaveProgressComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.LSWaveProgressComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSWaveProgressComponent.LSWaveProgressComponent.lsBattleGuiCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSWaveProgressComponent.LSWaveProgressComponent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### LSWaveProgressComponent.LSWaveProgressComponent.set_convoyDistanceIndicator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.LSWaveProgressComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSWaveProgressComponent.LSWaveProgressComponent.set_convoyHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.LSWaveProgressComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### LSWaveProgressComponent.LSWaveProgressComponent.set_convoyStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.LSWaveProgressComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSWaveProgressComponent.LSWaveProgressComponent.set_enemiesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.LSWaveProgressComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSWaveProgressComponent.LSWaveProgressComponent.set_enemiesStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.LSWaveProgressComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSWaveProgressComponent.LSWaveProgressComponent.set_healthBreakpoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSWaveProgressComponent.LSWaveProgressComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

## Relationships

- LSWaveProgressComponent.LSWaveProgressComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSWaveProgressComponent.LSWaveProgressComponent - **DECLARES_METHOD** -> LSWaveProgressComponent.LSWaveProgressComponent.set_convoyDistanceIndicator (Runtime class dictionary)
- LSWaveProgressComponent.LSWaveProgressComponent - **DECLARES_PROPERTY** -> LSWaveProgressComponent.LSWaveProgressComponent.lsBattleGuiCtrl (Runtime property descriptor)
- LSWaveProgressComponent.LSWaveProgressComponent - **DECLARES_METHOD** -> LSWaveProgressComponent.LSWaveProgressComponent._onAvatarReady (Runtime class dictionary)
- LSWaveProgressComponent.LSWaveProgressComponent - **DECLARES_METHOD** -> LSWaveProgressComponent.LSWaveProgressComponent.set_healthBreakpoints (Runtime class dictionary)
- LSWaveProgressComponent.LSWaveProgressComponent - **DECLARES_METHOD** -> LSWaveProgressComponent.LSWaveProgressComponent.set_enemiesInfo (Runtime class dictionary)
- LSWaveProgressComponent.LSWaveProgressComponent - **DECLARES_METHOD** -> LSWaveProgressComponent.LSWaveProgressComponent.set_convoyHealth (Runtime class dictionary)
- LSWaveProgressComponent.LSWaveProgressComponent - **DECLARES_METHOD** -> LSWaveProgressComponent.LSWaveProgressComponent.set_enemiesStatus (Runtime class dictionary)
- LSWaveProgressComponent.LSWaveProgressComponent - **DECLARES_METHOD** -> LSWaveProgressComponent.LSWaveProgressComponent.set_convoyStatus (Runtime class dictionary)
- LSWaveProgressComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSWaveProgressComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSWaveProgressComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSWaveProgressComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSWaveProgressComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSWaveProgressComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSWaveProgressComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSWaveProgressComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSWaveProgressComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSWaveProgressComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSWaveProgressComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSWaveProgressComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSWaveProgressComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSWaveProgressComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSWaveProgressComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSWaveProgressComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSWaveProgressComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSWaveProgressComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- LSWaveProgressComponent.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- LSWaveProgressComponent.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- LSWaveProgressComponent - **IMPORTS** -> typing (Runtime module namespace reference)
- LSWaveProgressComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSWaveProgressComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSWaveProgressComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSWaveProgressComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.start (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSWaveProgressComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSWaveProgressComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSWaveProgressComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSWaveProgressComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)