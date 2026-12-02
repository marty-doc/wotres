# comp7_core.avatar_input_handler.map_case_mode

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/comp7_core.avatar_input_handler.map_case_mode
- **Objects:** 77
- **Updated:** 2026-12-02 10:58:30

## Objects

### comp7_core.avatar_input_handler.map_case_mode

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/avatar_input_handler/map_case_mode.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "Comp7ArenaBoundArtilleryStrikeSelector", 
    "Comp7ArenaBoundPlaneStrikeSelector", 
    "Comp7PoiArtilleryStrikeSelector", 
    "Comp7PoiIlluminationFlareStrikeSelector", 
    "IBattleSessionProvider", 
    "Vector2", 
    "_ArenaBoundArtilleryStrikeSelector", 
    "_DEFAULT_STRIKE_DIRECTION", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_Comp7ArenaBoundArtilleryStrikeSelector__onRoleEquipmentStateChanged", 
    "_Comp7ArenaBoundArtilleryStrikeSelector__sessionProvider", 
    "_getAreaSize", 
    "_getRadius", 
    "destroy"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, Equipment and Consumables

### comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector._Comp7ArenaBoundArtilleryStrikeSelector__onRoleEquipmentStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Battle Logic, Entities and Components

### comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector._getAreaSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, Equipment and Consumables

### comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector._getRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, Equipment and Consumables

### comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Damage and Destruction, Entities and Components

### comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundPlaneStrikeSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.Comp7PoiArtilleryStrikeSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getAreaSize", 
    "_getRadius"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector"
  ]
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.Comp7PoiArtilleryStrikeSelector._getAreaSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Comp7PoiArtilleryStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.Comp7PoiArtilleryStrikeSelector._getRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Comp7PoiArtilleryStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.Comp7PoiIlluminationFlareStrikeSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getAreaSize", 
    "_getRadius"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Comp7PoiIlluminationFlareStrikeSelector._getAreaSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Comp7PoiIlluminationFlareStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Comp7PoiIlluminationFlareStrikeSelector._getRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Comp7PoiIlluminationFlareStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Controls and Input, Battle Logic, Entities and Components, Equipment and Consumables

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, Equipment and Consumables

### comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### comp7_core.avatar_input_handler.map_case_mode.Vector2

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Vector2.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Vector2.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Vector2.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Vector2.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Vector2.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Vector2.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Vector2.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Vector2.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector2) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Vector2.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Vector2.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Vector2.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Vector2.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Vector2.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Vector2.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Vector2.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Vector2.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Vector2.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector2, arg0: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Vector2.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Vector2.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Vector2.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode.Vector2.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ArenaBoundArtilleryStrikeSelector__intersected", 
    "_getRadius", 
    "destroy", 
    "tick"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector", 
    "AvatarInputHandler.MapCaseMode._VehiclesSelector"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, Equipment and Consumables

### comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector._ArenaBoundArtilleryStrikeSelector__intersected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, Equipment and Consumables

### comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector._getRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, Equipment and Consumables

### comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Damage and Destruction, Entities and Components

### comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, Equipment and Consumables

### comp7_core.avatar_input_handler.map_case_mode._logger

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

## Relationships

- comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector (Runtime class __bases__)
- comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector._getAreaSize (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector._getRadius (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector.destroy (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector._Comp7ArenaBoundArtilleryStrikeSelector__onRoleEquipmentStateChanged (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7_core.avatar_input_handler.map_case_mode.Comp7PoiIlluminationFlareStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector (Runtime class __bases__)
- comp7_core.avatar_input_handler.map_case_mode.Comp7PoiIlluminationFlareStrikeSelector - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Comp7PoiIlluminationFlareStrikeSelector._getAreaSize (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Comp7PoiIlluminationFlareStrikeSelector - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Comp7PoiIlluminationFlareStrikeSelector._getRadius (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector (Runtime class __bases__)
- comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._VehiclesSelector (Runtime class __bases__)
- comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector._getRadius (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector._ArenaBoundArtilleryStrikeSelector__intersected (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector.destroy (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode._ArenaBoundArtilleryStrikeSelector.tick (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Comp7PoiArtilleryStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector (Runtime class __bases__)
- comp7_core.avatar_input_handler.map_case_mode.Comp7PoiArtilleryStrikeSelector - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Comp7PoiArtilleryStrikeSelector._getAreaSize (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Comp7PoiArtilleryStrikeSelector - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Comp7PoiArtilleryStrikeSelector._getRadius (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7_core.avatar_input_handler.map_case_mode - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundPlaneStrikeSelector - **INHERITS** -> comp7_core.avatar_input_handler.map_case_mode.Comp7ArenaBoundArtilleryStrikeSelector (Runtime class __bases__)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.dynamic (Runtime property descriptor)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.battleCache (Runtime property descriptor)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.start (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.exit (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.stop (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.shared (Runtime property descriptor)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.invitations (Runtime property descriptor)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.getCtx (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Vector2.set (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Vector2.flatDistTo (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 - **DECLARES_PROPERTY** -> comp7_core.avatar_input_handler.map_case_mode.Vector2.y (Runtime property descriptor)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Vector2.tuple (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 - **DECLARES_PROPERTY** -> comp7_core.avatar_input_handler.map_case_mode.Vector2.length (Runtime property descriptor)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Vector2.normalise (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 - **DECLARES_PROPERTY** -> comp7_core.avatar_input_handler.map_case_mode.Vector2.lengthSquared (Runtime property descriptor)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Vector2.distSqrTo (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Vector2.distTo (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 - **DECLARES_PROPERTY** -> comp7_core.avatar_input_handler.map_case_mode.Vector2.x (Runtime property descriptor)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Vector2.angle (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 - **DECLARES_PROPERTY** -> comp7_core.avatar_input_handler.map_case_mode.Vector2.isReference (Runtime property descriptor)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Vector2.cross2D (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Vector2.getVector (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Vector2.scale (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Vector2.setVector (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Vector2.list (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Vector2.setPitchYaw (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Vector2.signedAngle (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Vector2.flatDistSqrTo (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode.Vector2 - **DECLARES_METHOD** -> comp7_core.avatar_input_handler.map_case_mode.Vector2.dot (Runtime class dictionary)
- comp7_core.avatar_input_handler.map_case_mode - **IMPORTS** -> BigWorld (Runtime module namespace reference)