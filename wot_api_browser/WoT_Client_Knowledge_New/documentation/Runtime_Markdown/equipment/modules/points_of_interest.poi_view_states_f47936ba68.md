# points_of_interest.poi_view_states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/points_of_interest.poi_view_states
- **Objects:** 65
- **Updated:** 2026-12-02 11:22:29

## Objects

### points_of_interest.poi_view_states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/points_of_interest/poi_view_states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CGF", 
    "IBattleSessionProvider", 
    "PointViewState", 
    "PointViewStateUpdater", 
    "VehicleViewState", 
    "VehicleViewStateUpdater", 
    "_ViewStateUpdater", 
    "absolute_import", 
    "dependency", 
    "namedtuple", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### points_of_interest.poi_view_states.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, User Interface

### points_of_interest.poi_view_states.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface

### points_of_interest.poi_view_states.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface

### points_of_interest.poi_view_states.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### points_of_interest.poi_view_states.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface

### points_of_interest.poi_view_states.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface

### points_of_interest.poi_view_states.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface

### points_of_interest.poi_view_states.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface

### points_of_interest.poi_view_states.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface

### points_of_interest.poi_view_states.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface

### points_of_interest.poi_view_states.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface

### points_of_interest.poi_view_states.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### points_of_interest.poi_view_states.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Controls and Input, Social Features and Communication

### points_of_interest.poi_view_states.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Security and Validation, Vehicles

### points_of_interest.poi_view_states.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface

### points_of_interest.poi_view_states.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Replays and Battle Recording

### points_of_interest.poi_view_states.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface

### points_of_interest.poi_view_states.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### points_of_interest.poi_view_states.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### points_of_interest.poi_view_states.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface

### points_of_interest.poi_view_states.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### points_of_interest.poi_view_states.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface

### points_of_interest.poi_view_states.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### points_of_interest.poi_view_states.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### points_of_interest.poi_view_states.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface, Vehicles

### points_of_interest.poi_view_states.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface

### points_of_interest.poi_view_states.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface

### points_of_interest.poi_view_states.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### points_of_interest.poi_view_states.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface

### points_of_interest.poi_view_states.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### points_of_interest.poi_view_states.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface

### points_of_interest.poi_view_states.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### points_of_interest.poi_view_states.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### points_of_interest.poi_view_states.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### points_of_interest.poi_view_states.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, User Interface, Vehicles

### points_of_interest.poi_view_states.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, User Interface, Vehicles

### points_of_interest.poi_view_states.PointViewState

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PointState(id, type, status, invader)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "id", 
    "invader", 
    "status", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### points_of_interest.poi_view_states.PointViewState._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.PointViewState"
}

**Additional Topics:** User Interface

### points_of_interest.poi_view_states.PointViewState._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PointState object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.PointViewState"
}

**Additional Topics:** User Interface

### points_of_interest.poi_view_states.PointViewState._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PointState object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.PointViewState"
}

**Additional Topics:** User Interface

### points_of_interest.poi_view_states.PointViewState.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.PointViewState"
}

**Additional Topics:** User Interface

### points_of_interest.poi_view_states.PointViewState.invader

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.PointViewState"
}

**Additional Topics:** User Interface

### points_of_interest.poi_view_states.PointViewState.status

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.PointViewState"
}

**Additional Topics:** User Interface

### points_of_interest.poi_view_states.PointViewState.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.PointViewState"
}

**Additional Topics:** User Interface

### points_of_interest.poi_view_states.PointViewStateUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getViewState", 
    "_getViewStateID"
  ], 
  "bases": [
    "points_of_interest.poi_view_states._ViewStateUpdater"
  ]
}

**Additional Topics:** User Interface

### points_of_interest.poi_view_states.PointViewStateUpdater._getViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.PointViewStateUpdater"
}

**Additional Topics:** User Interface

### points_of_interest.poi_view_states.PointViewStateUpdater._getViewStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.PointViewStateUpdater"
}

**Additional Topics:** User Interface

### points_of_interest.poi_view_states.VehicleViewState

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VehicleState(id, blockReasons)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "blockReasons", 
    "id"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Vehicles

### points_of_interest.poi_view_states.VehicleViewState._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.VehicleViewState"
}

**Additional Topics:** User Interface, Vehicles

### points_of_interest.poi_view_states.VehicleViewState._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehicleState object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.VehicleViewState"
}

**Additional Topics:** User Interface, Vehicles

### points_of_interest.poi_view_states.VehicleViewState._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehicleState object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.VehicleViewState"
}

**Additional Topics:** User Interface, Vehicles

### points_of_interest.poi_view_states.VehicleViewState.blockReasons

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.VehicleViewState"
}

**Additional Topics:** User Interface, Vehicles

### points_of_interest.poi_view_states.VehicleViewState.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.poi_view_states.VehicleViewState"
}

**Additional Topics:** User Interface, Vehicles

### points_of_interest.poi_view_states.VehicleViewStateUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getViewState", 
    "_getViewStateID"
  ], 
  "bases": [
    "points_of_interest.poi_view_states._ViewStateUpdater"
  ]
}

**Additional Topics:** User Interface, Vehicles

### points_of_interest.poi_view_states.VehicleViewStateUpdater._getViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.VehicleViewStateUpdater"
}

**Additional Topics:** User Interface, Vehicles

### points_of_interest.poi_view_states.VehicleViewStateUpdater._getViewStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states.VehicleViewStateUpdater"
}

**Additional Topics:** User Interface, Vehicles

### points_of_interest.poi_view_states._ViewStateUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ViewStateUpdater__guiSessionProvider", 
    "_ViewStateUpdater__invalidateViewState", 
    "_getViewState", 
    "_getViewStateID", 
    "clear", 
    "getState", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### points_of_interest.poi_view_states._ViewStateUpdater._ViewStateUpdater__invalidateViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states._ViewStateUpdater"
}

**Additional Topics:** User Interface, Security and Validation

### points_of_interest.poi_view_states._ViewStateUpdater._getViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states._ViewStateUpdater"
}

**Additional Topics:** User Interface

### points_of_interest.poi_view_states._ViewStateUpdater._getViewStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states._ViewStateUpdater"
}

**Additional Topics:** User Interface

### points_of_interest.poi_view_states._ViewStateUpdater.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states._ViewStateUpdater"
}

**Additional Topics:** User Interface

### points_of_interest.poi_view_states._ViewStateUpdater.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statesAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states._ViewStateUpdater"
}

**Additional Topics:** User Interface

### points_of_interest.poi_view_states._ViewStateUpdater.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statesAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.poi_view_states._ViewStateUpdater"
}

**Additional Topics:** User Interface

### points_of_interest.poi_view_states.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- points_of_interest.poi_view_states.PointViewState - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- points_of_interest.poi_view_states.PointViewState - **DECLARES_PROPERTY** -> points_of_interest.poi_view_states.PointViewState.status (Runtime property descriptor)
- points_of_interest.poi_view_states.PointViewState - **DECLARES_PROPERTY** -> points_of_interest.poi_view_states.PointViewState.invader (Runtime property descriptor)
- points_of_interest.poi_view_states.PointViewState - **DECLARES_METHOD** -> points_of_interest.poi_view_states.PointViewState._make (Runtime class dictionary)
- points_of_interest.poi_view_states.PointViewState - **DECLARES_METHOD** -> points_of_interest.poi_view_states.PointViewState._replace (Runtime class dictionary)
- points_of_interest.poi_view_states.PointViewState - **DECLARES_METHOD** -> points_of_interest.poi_view_states.PointViewState._asdict (Runtime class dictionary)
- points_of_interest.poi_view_states.PointViewState - **DECLARES_PROPERTY** -> points_of_interest.poi_view_states.PointViewState.id (Runtime property descriptor)
- points_of_interest.poi_view_states.PointViewState - **DECLARES_PROPERTY** -> points_of_interest.poi_view_states.PointViewState.type (Runtime property descriptor)
- points_of_interest.poi_view_states._ViewStateUpdater - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- points_of_interest.poi_view_states._ViewStateUpdater - **DECLARES_METHOD** -> points_of_interest.poi_view_states._ViewStateUpdater.getState (Runtime class dictionary)
- points_of_interest.poi_view_states._ViewStateUpdater - **DECLARES_METHOD** -> points_of_interest.poi_view_states._ViewStateUpdater._getViewState (Runtime class dictionary)
- points_of_interest.poi_view_states._ViewStateUpdater - **DECLARES_METHOD** -> points_of_interest.poi_view_states._ViewStateUpdater.clear (Runtime class dictionary)
- points_of_interest.poi_view_states._ViewStateUpdater - **DECLARES_METHOD** -> points_of_interest.poi_view_states._ViewStateUpdater.update (Runtime class dictionary)
- points_of_interest.poi_view_states._ViewStateUpdater - **DECLARES_METHOD** -> points_of_interest.poi_view_states._ViewStateUpdater._ViewStateUpdater__invalidateViewState (Runtime class dictionary)
- points_of_interest.poi_view_states._ViewStateUpdater - **DECLARES_METHOD** -> points_of_interest.poi_view_states._ViewStateUpdater._getViewStateID (Runtime class dictionary)
- points_of_interest.poi_view_states - **IMPORTS** -> CGF (Runtime module namespace reference)
- points_of_interest.poi_view_states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- points_of_interest.poi_view_states.VehicleViewStateUpdater - **INHERITS** -> points_of_interest.poi_view_states._ViewStateUpdater (Runtime class __bases__)
- points_of_interest.poi_view_states.VehicleViewStateUpdater - **DECLARES_METHOD** -> points_of_interest.poi_view_states.VehicleViewStateUpdater._getViewState (Runtime class dictionary)
- points_of_interest.poi_view_states.VehicleViewStateUpdater - **DECLARES_METHOD** -> points_of_interest.poi_view_states.VehicleViewStateUpdater._getViewStateID (Runtime class dictionary)
- points_of_interest.poi_view_states.VehicleViewState - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- points_of_interest.poi_view_states.VehicleViewState - **DECLARES_METHOD** -> points_of_interest.poi_view_states.VehicleViewState._make (Runtime class dictionary)
- points_of_interest.poi_view_states.VehicleViewState - **DECLARES_PROPERTY** -> points_of_interest.poi_view_states.VehicleViewState.blockReasons (Runtime property descriptor)
- points_of_interest.poi_view_states.VehicleViewState - **DECLARES_PROPERTY** -> points_of_interest.poi_view_states.VehicleViewState.id (Runtime property descriptor)
- points_of_interest.poi_view_states.VehicleViewState - **DECLARES_METHOD** -> points_of_interest.poi_view_states.VehicleViewState._replace (Runtime class dictionary)
- points_of_interest.poi_view_states.VehicleViewState - **DECLARES_METHOD** -> points_of_interest.poi_view_states.VehicleViewState._asdict (Runtime class dictionary)
- points_of_interest.poi_view_states - **IMPORTS** -> typing (Runtime module namespace reference)
- points_of_interest.poi_view_states.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_PROPERTY** -> points_of_interest.poi_view_states.IBattleSessionProvider.dynamic (Runtime property descriptor)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_PROPERTY** -> points_of_interest.poi_view_states.IBattleSessionProvider.battleCache (Runtime property descriptor)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_PROPERTY** -> points_of_interest.poi_view_states.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.start (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.exit (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_PROPERTY** -> points_of_interest.poi_view_states.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.stop (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_PROPERTY** -> points_of_interest.poi_view_states.IBattleSessionProvider.shared (Runtime property descriptor)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_PROPERTY** -> points_of_interest.poi_view_states.IBattleSessionProvider.invitations (Runtime property descriptor)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.getCtx (Runtime class dictionary)
- points_of_interest.poi_view_states.IBattleSessionProvider - **DECLARES_METHOD** -> points_of_interest.poi_view_states.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- points_of_interest.poi_view_states.PointViewStateUpdater - **INHERITS** -> points_of_interest.poi_view_states._ViewStateUpdater (Runtime class __bases__)
- points_of_interest.poi_view_states.PointViewStateUpdater - **DECLARES_METHOD** -> points_of_interest.poi_view_states.PointViewStateUpdater._getViewState (Runtime class dictionary)
- points_of_interest.poi_view_states.PointViewStateUpdater - **DECLARES_METHOD** -> points_of_interest.poi_view_states.PointViewStateUpdater._getViewStateID (Runtime class dictionary)