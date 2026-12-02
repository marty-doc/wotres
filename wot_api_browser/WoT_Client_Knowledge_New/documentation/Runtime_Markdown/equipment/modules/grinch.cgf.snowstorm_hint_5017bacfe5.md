# grinch.cgf.snowstorm_hint

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.cgf.snowstorm_hint
- **Objects:** 50
- **Updated:** 2026-12-02 11:00:12

## Objects

### grinch.cgf.snowstorm_hint

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/cgf/snowstorm_hint.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AreaTriggerComponent", 
    "CGF", 
    "GrinchSnowstormTriggerComponent", 
    "IBattleSessionProvider", 
    "SnowstormHintSystem", 
    "absolute_import", 
    "dependency", 
    "getVehicleFromGO"
  ]
}

### grinch.cgf.snowstorm_hint.AreaTriggerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addEnterReaction", 
    "addExitReaction", 
    "addFilter", 
    "getObjectsInProximity", 
    "removeEnterReaction", 
    "removeExitReaction"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.snowstorm_hint.AreaTriggerComponent.addEnterReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addEnterReaction(self: Triggers.AreaTriggerComponent, arg0: BW::ScriptObject) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.AreaTriggerComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.snowstorm_hint.AreaTriggerComponent.addExitReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addExitReaction(self: Triggers.AreaTriggerComponent, arg0: BW::ScriptObject) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.AreaTriggerComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.snowstorm_hint.AreaTriggerComponent.addFilter

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addFilter(self: Triggers.AreaTriggerComponent, filter: BW::ScriptObject, dynamic: bool = False) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.AreaTriggerComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.snowstorm_hint.AreaTriggerComponent.getObjectsInProximity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.snowstorm_hint.AreaTriggerComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.snowstorm_hint.AreaTriggerComponent.removeEnterReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeEnterReaction(self: Triggers.AreaTriggerComponent, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.AreaTriggerComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.snowstorm_hint.AreaTriggerComponent.removeExitReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeExitReaction(self: Triggers.AreaTriggerComponent, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.AreaTriggerComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.snowstorm_hint.GrinchSnowstormTriggerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.snowstorm_hint.IBattleSessionProvider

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

**Additional Topics:** Battle Logic

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Social Features and Communication

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Security and Validation, Vehicles

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Vehicles

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Vehicles

### grinch.cgf.snowstorm_hint.SnowstormHintSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "Activated", 
    "Deactivated", 
    "Reactions", 
    "TriggerAccess", 
    "_SnowstormHintSystem__guiSessionProvider", 
    "_SnowstormHintSystem__onEnter", 
    "_SnowstormHintSystem__onExit", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.snowstorm_hint.SnowstormHintSystem._SnowstormHintSystem__onEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, snowstormGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.SnowstormHintSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.snowstorm_hint.SnowstormHintSystem._SnowstormHintSystem__onExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, snowstormGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.SnowstormHintSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.snowstorm_hint.SnowstormHintSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.snowstorm_hint.SnowstormHintSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.snowstorm_hint.getVehicleFromGO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID, gameObject)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

## Relationships

- grinch.cgf.snowstorm_hint.GrinchSnowstormTriggerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.snowstorm_hint - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.cgf.snowstorm_hint.SnowstormHintSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.snowstorm_hint.SnowstormHintSystem - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.SnowstormHintSystem._SnowstormHintSystem__onExit (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.SnowstormHintSystem - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.SnowstormHintSystem.update (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.SnowstormHintSystem - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.SnowstormHintSystem._SnowstormHintSystem__onEnter (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.AreaTriggerComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- grinch.cgf.snowstorm_hint.AreaTriggerComponent - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.AreaTriggerComponent.removeExitReaction (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.AreaTriggerComponent - **DECLARES_PROPERTY** -> grinch.cgf.snowstorm_hint.AreaTriggerComponent.getObjectsInProximity (Runtime property descriptor)
- grinch.cgf.snowstorm_hint.AreaTriggerComponent - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.AreaTriggerComponent.addFilter (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.AreaTriggerComponent - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.AreaTriggerComponent.removeEnterReaction (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.AreaTriggerComponent - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.AreaTriggerComponent.addEnterReaction (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.AreaTriggerComponent - **DECLARES_METHOD** -> grinch.cgf.snowstorm_hint.AreaTriggerComponent.addExitReaction (Runtime class dictionary)
- grinch.cgf.snowstorm_hint - **IMPORTS** -> CGF (Runtime module namespace reference)