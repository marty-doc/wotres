# vehicles.entities.vehicle_trackers.events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Events and Handlers
- **Identifier:** REPL://module/vehicles.entities.vehicle_trackers.events
- **Objects:** 46
- **Updated:** 2026-12-02 11:23:23

## Objects

### vehicles.entities.vehicle_trackers.events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/entities/vehicle_trackers/events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "ClientEventsContainer", 
    "ContainersListener", 
    "IVehicleEntityTrackerLogic", 
    "IVehicleEventsListenerLogic", 
    "UNKNOWN_VEHICLE_ID", 
    "VehicleEntityTracker", 
    "absolute_import", 
    "eventHandler", 
    "g_playerEvents", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.events.ClientEventsContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_createCoreIntegration", 
    "_createEventsDebugger", 
    "_createLateEvent", 
    "_createTimeIntervalEvent", 
    "hasListeners"
  ], 
  "bases": [
    "events_container.EventsContainer", 
    "events_containers.common.containers.interfaces.IClientEventsContainer"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.events.ClientEventsContainer._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.events.ClientEventsContainer._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics, Vehicles

### vehicles.entities.vehicle_trackers.events.ClientEventsContainer._createLateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lateCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.events.ClientEventsContainer._createTimeIntervalEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.events.ClientEventsContainer.hasListeners

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.entities.vehicle_trackers.events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.events.ContainersListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo"
  ], 
  "bases": [
    "events_handler.EventsHandler", 
    "events_containers.common.containers.interfaces.IClientEventsContainerListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.events.ContainersListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.ContainersListener"
}

### vehicles.entities.vehicle_trackers.events.ContainersListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.ContainersListener"
}

### vehicles.entities.vehicle_trackers.events.IVehicleEntityTrackerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "onVehicleEntityCatching", 
    "onVehicleEntityReleasing", 
    "startTracking", 
    "stopTracking", 
    "trackedVehicle", 
    "updateTracking"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_trackers.events.IVehicleEntityTrackerLogic.startTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.IVehicleEntityTrackerLogic"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_trackers.events.IVehicleEntityTrackerLogic.stopTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.IVehicleEntityTrackerLogic"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_trackers.events.IVehicleEntityTrackerLogic.trackedVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.entities.vehicle_trackers.events.IVehicleEntityTrackerLogic"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_trackers.events.IVehicleEntityTrackerLogic.updateTracking

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.IVehicleEntityTrackerLogic"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "onAppearanceReady", 
    "onAppearanceReset", 
    "onCollectAmmoStates", 
    "onCollectShotParams", 
    "onCurrentShellChanged", 
    "onDiscreteShotDone", 
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed", 
    "onObserverVehicleDataUpdated", 
    "onShowDamageFromShot", 
    "onSiegeStateUpdated", 
    "onVehicleDestroyed", 
    "onVehicleHealthChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onCollectAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onCollectShotParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotParamsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onCurrentShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onDiscreteShotDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onObserverVehicleDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic"
}

### vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onShowDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitPoints, effectsIndex, damageFactor, lastMaterialIsShield)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onVehicleDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onVehicleHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newHealth, oldHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.events.UNKNOWN_VEHICLE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.events.VehicleEntityTracker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_VehicleEntityTracker__catchVehicleEntity", 
    "_VehicleEntityTracker__invalidateVehicleEntity", 
    "_VehicleEntityTracker__lateVehicleEntityHandler", 
    "_VehicleEntityTracker__releaseVehicleEntity", 
    "destroy", 
    "lateSubscribe", 
    "onVehicleDestroyed", 
    "onVehicleEntityCreated", 
    "startTracking", 
    "stopTracking", 
    "trackedVehicle", 
    "unsubscribe", 
    "updateTracking"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
  ]
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_trackers.events.VehicleEntityTracker._VehicleEntityTracker__catchVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_trackers.events.VehicleEntityTracker._VehicleEntityTracker__invalidateVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Security and Validation

### vehicles.entities.vehicle_trackers.events.VehicleEntityTracker._VehicleEntityTracker__lateVehicleEntityHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_trackers.events.VehicleEntityTracker._VehicleEntityTracker__releaseVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_trackers.events.VehicleEntityTracker.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### vehicles.entities.vehicle_trackers.events.VehicleEntityTracker.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_trackers.events.VehicleEntityTracker.onVehicleDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### vehicles.entities.vehicle_trackers.events.VehicleEntityTracker.onVehicleEntityCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_trackers.events.VehicleEntityTracker.startTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_trackers.events.VehicleEntityTracker.stopTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_trackers.events.VehicleEntityTracker.trackedVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.entities.vehicle_trackers.events.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_trackers.events.VehicleEntityTracker.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_trackers.events.VehicleEntityTracker.updateTracking

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.events.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_trackers.events.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.events.g_playerEvents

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

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

## Relationships

- vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onObserverVehicleDataUpdated (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onCollectAmmoStates (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onSiegeStateUpdated (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onVehicleHealthChanged (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onAppearanceReady (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onDynamicComponentCreated (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onCollectShotParams (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onAppearanceReset (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onCurrentShellChanged (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onDynamicComponentDestroyed (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onVehicleDestroyed (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onShowDamageFromShot (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.IVehicleEventsListenerLogic.onDiscreteShotDone (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.ContainersListener - **INHERITS** -> events_handler.EventsHandler (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.events.ContainersListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.events.ContainersListener - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.ContainersListener.subscribeTo (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.ContainersListener - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events - **IMPORTS** -> weakref (Runtime module namespace reference)
- vehicles.entities.vehicle_trackers.events.IVehicleEntityTrackerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.events.IVehicleEntityTrackerLogic - **DECLARES_PROPERTY** -> vehicles.entities.vehicle_trackers.events.IVehicleEntityTrackerLogic.trackedVehicle (Runtime property descriptor)
- vehicles.entities.vehicle_trackers.events.IVehicleEntityTrackerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.IVehicleEntityTrackerLogic.startTracking (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.IVehicleEntityTrackerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.IVehicleEntityTrackerLogic.updateTracking (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.IVehicleEntityTrackerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.IVehicleEntityTrackerLogic.stopTracking (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.ClientEventsContainer - **INHERITS** -> events_container.EventsContainer (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.events.ClientEventsContainer - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.ClientEventsContainer._createCoreIntegration (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.ClientEventsContainer._createLateEvent (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.ClientEventsContainer._createEventsDebugger (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.ClientEventsContainer._createTimeIntervalEvent (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.ClientEventsContainer - **DECLARES_PROPERTY** -> vehicles.entities.vehicle_trackers.events.ClientEventsContainer.hasListeners (Runtime property descriptor)
- vehicles.entities.vehicle_trackers.events - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.entities.vehicle_trackers.events - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- vehicles.entities.vehicle_trackers.events.VehicleEntityTracker - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.events.VehicleEntityTracker - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.events.VehicleEntityTracker - **INHERITS** -> vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.events.VehicleEntityTracker - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.events.VehicleEntityTracker - **DECLARES_PROPERTY** -> vehicles.entities.vehicle_trackers.events.VehicleEntityTracker.trackedVehicle (Runtime property descriptor)
- vehicles.entities.vehicle_trackers.events.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.VehicleEntityTracker.startTracking (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.VehicleEntityTracker._VehicleEntityTracker__invalidateVehicleEntity (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.VehicleEntityTracker.onVehicleEntityCreated (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.VehicleEntityTracker.updateTracking (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.VehicleEntityTracker.stopTracking (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.VehicleEntityTracker.unsubscribe (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.VehicleEntityTracker.onVehicleDestroyed (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.VehicleEntityTracker.lateSubscribe (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.VehicleEntityTracker._VehicleEntityTracker__catchVehicleEntity (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.VehicleEntityTracker._VehicleEntityTracker__lateVehicleEntityHandler (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.VehicleEntityTracker.destroy (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.events.VehicleEntityTracker._VehicleEntityTracker__releaseVehicleEntity (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.events - **IMPORTS** -> BigWorld (Runtime module namespace reference)