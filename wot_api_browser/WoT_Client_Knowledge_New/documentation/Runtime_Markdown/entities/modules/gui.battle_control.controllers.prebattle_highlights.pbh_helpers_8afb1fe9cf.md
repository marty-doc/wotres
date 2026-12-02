# gui.battle_control.controllers.prebattle_highlights.pbh_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.prebattle_highlights.pbh_helpers
- **Objects:** 82
- **Updated:** 2026-12-02 11:04:10

## Objects

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/prebattle_highlights/pbh_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BigWorld", 
    "CONST_CONTAINER", 
    "IBattleSessionProvider", 
    "PbhAnchorData", 
    "PbhSounds", 
    "PyPrefabPathComponent", 
    "TANK_POS_TEMPLATE", 
    "TransformComponent", 
    "_PBH_ANCHOR_TAG", 
    "_PBH_PET_ANCHOR_TEMPLATE", 
    "_PBH_PREFAB_TAG", 
    "_PBH_SPACE_PREFAB_TAG", 
    "_logger", 
    "absolute_import", 
    "first", 
    "getGlobalTagStorage", 
    "getPbhAnchorData", 
    "getPbhPetAnchorGo", 
    "getPbhPrefabGo", 
    "getPbhSpacePrefab", 
    "getPointTransformComponent", 
    "getSpaceID", 
    "logging", 
    "namedtuple", 
    "replace_none_kwargs", 
    "timeUntilEndOfPeriod", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider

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

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PbhAnchorData(go, prefabPath)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "go", 
    "prefabPath"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PbhAnchorData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PbhAnchorData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData.go

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData.prefabPath

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ENTER_EVENT", 
    "ESC_EVENT", 
    "EXIT_EVENT", 
    "GROUP", 
    "GROUP_OFF", 
    "GROUP_ON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PyPrefabPathComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "prefabPath", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, File System and Packages

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TANK_POS_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pbh_top{}_{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "position", 
    "rotation", 
    "rotationPYR", 
    "rotationYPR", 
    "scale", 
    "transform", 
    "worldPosition", 
    "worldRotation", 
    "worldRotationPYR", 
    "worldRotationYPR", 
    "worldScale", 
    "worldTransform"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.rotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.rotationPYR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.rotationYPR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.transform

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldRotationPYR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldRotationYPR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldTransform

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers._PBH_ANCHOR_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pbh_anchor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers._PBH_PET_ANCHOR_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pbh_pet_top{}_{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers._PBH_PREFAB_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pbh_root

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers._PBH_SPACE_PREFAB_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pbh_space_object

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers._logger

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.getGlobalTagStorage

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

getGlobalTagStorage(spaceID: int) -> GenericComponents.GlobalTagStorage

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.getPbhAnchorData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.getPbhPetAnchorGo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (position, size)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.getPbhPrefabGo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.getPbhSpacePrefab

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.getPointTransformComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (position, size)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.getSpaceID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.replace_none_kwargs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_helpers.timeUntilEndOfPeriod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldScale (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldPosition (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.scale (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldRotationYPR (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.transform (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldTransform (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldRotationPYR (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.rotationYPR (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.rotationPYR (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.position (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.rotation (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.TransformComponent.worldRotation (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData.prefabPath (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData._make (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData._replace (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData._asdict (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhAnchorData.go (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PyPrefabPathComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.replace_none_kwargs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.PbhSounds - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_helpers.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_helpers - **IMPORTS** -> BigWorld (Runtime module namespace reference)