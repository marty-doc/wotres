# battleground.simulation_movement_tracker

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battleground.simulation_movement_tracker
- **Objects:** 59
- **Updated:** 2026-12-02 10:57:51

## Objects

### battleground.simulation_movement_tracker

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/battleground/simulation_movement_tracker.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "ShotMapData", 
    "SimulationMovementData", 
    "SimulationMovementTracker", 
    "_logger", 
    "absolute_import", 
    "decodeGunAngles", 
    "deque", 
    "division", 
    "g_playerEvents", 
    "isPlayerAvatar", 
    "itertools", 
    "logging", 
    "namedtuple"
  ]
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Physics and Movement, Battle Modes and Scenarios, Equipment and Consumables

### battleground.simulation_movement_tracker.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Vehicle Physics and Movement, Client-Server Communication, Equipment and Consumables, Events and Handlers

### battleground.simulation_movement_tracker.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.CallbackDelayer"
}

**Additional Topics:** Vehicle Physics and Movement, Client-Server Communication, Equipment and Consumables, Events and Handlers

### battleground.simulation_movement_tracker.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.CallbackDelayer"
}

**Additional Topics:** Vehicle Physics and Movement, Client-Server Communication, Equipment and Consumables, Events and Handlers

### battleground.simulation_movement_tracker.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.CallbackDelayer"
}

**Additional Topics:** Vehicle Physics and Movement, Client-Server Communication, Equipment and Consumables, Events and Handlers

### battleground.simulation_movement_tracker.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.CallbackDelayer"
}

**Additional Topics:** Vehicle Physics and Movement, Client-Server Communication, Damage and Destruction, Equipment and Consumables

### battleground.simulation_movement_tracker.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.CallbackDelayer"
}

**Additional Topics:** Vehicle Physics and Movement, Client-Server Communication, Equipment and Consumables, Events and Handlers

### battleground.simulation_movement_tracker.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.CallbackDelayer"
}

**Additional Topics:** Vehicle Physics and Movement, Client-Server Communication, Equipment and Consumables, Events and Handlers

### battleground.simulation_movement_tracker.ShotMapData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ShotMapData(dataID, lastDuration)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "dataID", 
    "lastDuration"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.ShotMapData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.ShotMapData"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.ShotMapData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ShotMapData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.ShotMapData"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.ShotMapData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ShotMapData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.ShotMapData"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.ShotMapData.dataID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulation_movement_tracker.ShotMapData"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.ShotMapData.lastDuration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulation_movement_tracker.ShotMapData"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.SimulationMovementData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SimulationMovementData(duration, position, direction, turretYaw, gunPitch, trackState)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "direction", 
    "duration", 
    "gunPitch", 
    "position", 
    "trackState", 
    "turretYaw"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables, Turrets and Guns

### battleground.simulation_movement_tracker.SimulationMovementData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementData"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.SimulationMovementData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SimulationMovementData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementData"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.SimulationMovementData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SimulationMovementData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementData"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.SimulationMovementData.direction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementData"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.SimulationMovementData.duration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementData"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.SimulationMovementData.gunPitch

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementData"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.SimulationMovementData.position

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementData"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.SimulationMovementData.trackState

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementData"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.SimulationMovementData.turretYaw

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementData"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables, Turrets and Guns

### battleground.simulation_movement_tracker.SimulationMovementTracker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_SimulationMovementTracker__MAX_TIME_TILL_DEATH", 
    "_SimulationMovementTracker__PENDING_SHOT_ID", 
    "_SimulationMovementTracker__cleanupSnapshots", 
    "_SimulationMovementTracker__getGunAngles", 
    "_SimulationMovementTracker__makeSnapshotID", 
    "_SimulationMovementTracker__onArenaPeriodChange", 
    "_SimulationMovementTracker__onTracerReceived", 
    "_SimulationMovementTracker__tick", 
    "clearSnapshot", 
    "create", 
    "destroy", 
    "getData", 
    "getSnapshot", 
    "saveSnapshot", 
    "setPendingShotID", 
    "start", 
    "stop"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__cleanupSnapshots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__getGunAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (veh)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__makeSnapshotID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (shotID, isKill)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__onTracerReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Visual Effects, Equipment and Consumables

### battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables, Timers and Scheduling

### battleground.simulation_movement_tracker.SimulationMovementTracker.clearSnapshot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.SimulationMovementTracker.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.SimulationMovementTracker.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Damage and Destruction, Equipment and Consumables

### battleground.simulation_movement_tracker.SimulationMovementTracker.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.SimulationMovementTracker.getSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID, isKill)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.SimulationMovementTracker.saveSnapshot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.SimulationMovementTracker.setPendingShotID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.SimulationMovementTracker.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.SimulationMovementTracker.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker._logger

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

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables, Logging and Diagnostics

### battleground.simulation_movement_tracker.decodeGunAngles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (code, pitchLimits)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.deque

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.deque.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the right side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.deque"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.deque.appendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the left side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.deque"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.deque.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.deque"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.deque.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.deque"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.deque.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the right side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.deque"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.deque.extendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the left side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.deque"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.deque.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the rightmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.deque"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.deque.popleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the leftmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.deque"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.deque.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.remove(value) -- remove first occurrence of value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.deque"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.deque.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.deque"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.deque.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Rotate the deque n steps to the right (default n=1).  If n is negative, rotates left.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulation_movement_tracker.deque"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulation_movement_tracker.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables, Events and Handlers

### battleground.simulation_movement_tracker.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement, Entities and Components, Equipment and Consumables

### battleground.simulation_movement_tracker.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

## Relationships

- battleground.simulation_movement_tracker - **IMPORTS** -> logging (Runtime module namespace reference)
- battleground.simulation_movement_tracker.SimulationMovementData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- battleground.simulation_movement_tracker.SimulationMovementData - **DECLARES_PROPERTY** -> battleground.simulation_movement_tracker.SimulationMovementData.gunPitch (Runtime property descriptor)
- battleground.simulation_movement_tracker.SimulationMovementData - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.SimulationMovementData._make (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementData - **DECLARES_PROPERTY** -> battleground.simulation_movement_tracker.SimulationMovementData.direction (Runtime property descriptor)
- battleground.simulation_movement_tracker.SimulationMovementData - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.SimulationMovementData._replace (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementData - **DECLARES_PROPERTY** -> battleground.simulation_movement_tracker.SimulationMovementData.trackState (Runtime property descriptor)
- battleground.simulation_movement_tracker.SimulationMovementData - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.SimulationMovementData._asdict (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementData - **DECLARES_PROPERTY** -> battleground.simulation_movement_tracker.SimulationMovementData.duration (Runtime property descriptor)
- battleground.simulation_movement_tracker.SimulationMovementData - **DECLARES_PROPERTY** -> battleground.simulation_movement_tracker.SimulationMovementData.turretYaw (Runtime property descriptor)
- battleground.simulation_movement_tracker.SimulationMovementData - **DECLARES_PROPERTY** -> battleground.simulation_movement_tracker.SimulationMovementData.position (Runtime property descriptor)
- battleground.simulation_movement_tracker.deque - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.simulation_movement_tracker.deque - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.deque.extend (Runtime class dictionary)
- battleground.simulation_movement_tracker.deque - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.deque.appendleft (Runtime class dictionary)
- battleground.simulation_movement_tracker.deque - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.deque.popleft (Runtime class dictionary)
- battleground.simulation_movement_tracker.deque - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.deque.pop (Runtime class dictionary)
- battleground.simulation_movement_tracker.deque - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.deque.remove (Runtime class dictionary)
- battleground.simulation_movement_tracker.deque - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.deque.append (Runtime class dictionary)
- battleground.simulation_movement_tracker.deque - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.deque.reverse (Runtime class dictionary)
- battleground.simulation_movement_tracker.deque - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.deque.count (Runtime class dictionary)
- battleground.simulation_movement_tracker.deque - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.deque.rotate (Runtime class dictionary)
- battleground.simulation_movement_tracker.deque - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.deque.clear (Runtime class dictionary)
- battleground.simulation_movement_tracker.deque - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.deque.extendleft (Runtime class dictionary)
- battleground.simulation_movement_tracker.ShotMapData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- battleground.simulation_movement_tracker.ShotMapData - **DECLARES_PROPERTY** -> battleground.simulation_movement_tracker.ShotMapData.dataID (Runtime property descriptor)
- battleground.simulation_movement_tracker.ShotMapData - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.ShotMapData._make (Runtime class dictionary)
- battleground.simulation_movement_tracker.ShotMapData - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.ShotMapData._replace (Runtime class dictionary)
- battleground.simulation_movement_tracker.ShotMapData - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.ShotMapData._asdict (Runtime class dictionary)
- battleground.simulation_movement_tracker.ShotMapData - **DECLARES_PROPERTY** -> battleground.simulation_movement_tracker.ShotMapData.lastDuration (Runtime property descriptor)
- battleground.simulation_movement_tracker.SimulationMovementTracker - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.simulation_movement_tracker.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__onArenaPeriodChange (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.SimulationMovementTracker.setPendingShotID (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.SimulationMovementTracker.stop (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__cleanupSnapshots (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__makeSnapshotID (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.SimulationMovementTracker.getSnapshot (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__onTracerReceived (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.SimulationMovementTracker.clearSnapshot (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.SimulationMovementTracker.create (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.SimulationMovementTracker.saveSnapshot (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__tick (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.SimulationMovementTracker.start (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.SimulationMovementTracker._SimulationMovementTracker__getGunAngles (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.SimulationMovementTracker.destroy (Runtime class dictionary)
- battleground.simulation_movement_tracker.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.SimulationMovementTracker.getData (Runtime class dictionary)
- battleground.simulation_movement_tracker.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.simulation_movement_tracker.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- battleground.simulation_movement_tracker.CallbackDelayer - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- battleground.simulation_movement_tracker.CallbackDelayer - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.CallbackDelayer.delayCallback (Runtime class dictionary)
- battleground.simulation_movement_tracker.CallbackDelayer - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- battleground.simulation_movement_tracker.CallbackDelayer - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- battleground.simulation_movement_tracker.CallbackDelayer - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.CallbackDelayer.destroy (Runtime class dictionary)
- battleground.simulation_movement_tracker.CallbackDelayer - **DECLARES_METHOD** -> battleground.simulation_movement_tracker.CallbackDelayer.stopCallback (Runtime class dictionary)
- battleground.simulation_movement_tracker - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battleground.simulation_movement_tracker - **IMPORTS** -> itertools (Runtime module namespace reference)
- battleground.simulation_movement_tracker - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- battleground.simulation_movement_tracker - **IMPORTS** -> BigWorld (Runtime module namespace reference)