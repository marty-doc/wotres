# script_component.ScriptComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/script_component.ScriptComponent
- **Objects:** 48
- **Updated:** 2026-12-02 11:22:40

## Objects

### script_component.ScriptComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/script_component/ScriptComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "Avatar", 
    "BigWorld", 
    "IBattleSessionProvider", 
    "ScriptComponent", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "isPlayerAvatar", 
    "logging", 
    "nextTick"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### script_component.ScriptComponent.IBattleSessionProvider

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

### script_component.ScriptComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### script_component.ScriptComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### script_component.ScriptComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### script_component.ScriptComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### script_component.ScriptComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### script_component.ScriptComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### script_component.ScriptComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### script_component.ScriptComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### script_component.ScriptComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### script_component.ScriptComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### script_component.ScriptComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### script_component.ScriptComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### script_component.ScriptComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### script_component.ScriptComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### script_component.ScriptComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### script_component.ScriptComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### script_component.ScriptComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### script_component.ScriptComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### script_component.ScriptComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### script_component.ScriptComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### script_component.ScriptComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### script_component.ScriptComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### script_component.ScriptComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### script_component.ScriptComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### script_component.ScriptComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### script_component.ScriptComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### script_component.ScriptComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### script_component.ScriptComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### script_component.ScriptComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### script_component.ScriptComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### script_component.ScriptComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### script_component.ScriptComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### script_component.ScriptComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### script_component.ScriptComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### script_component.ScriptComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### script_component.ScriptComponent.ScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "REQUIRED_BONUS_CAP", 
    "_ScriptComponent__checkBonusCaps", 
    "_ScriptComponent__onAvatarReady", 
    "_ScriptComponent__sessionProvider", 
    "_isAvatarReady", 
    "_onAvatarReady", 
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.StaticScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### script_component.ScriptComponent.ScriptComponent._ScriptComponent__checkBonusCaps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.ScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### script_component.ScriptComponent.ScriptComponent._ScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.ScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### script_component.ScriptComponent.ScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "script_component.ScriptComponent.ScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### script_component.ScriptComponent.ScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.ScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### script_component.ScriptComponent.ScriptComponent.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.ScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### script_component.ScriptComponent.ScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "script_component.ScriptComponent.ScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### script_component.ScriptComponent._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### script_component.ScriptComponent.g_playerEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### script_component.ScriptComponent.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### script_component.ScriptComponent.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

## Relationships

- script_component.ScriptComponent - **IMPORTS** -> logging (Runtime module namespace reference)
- script_component.ScriptComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> script_component.ScriptComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> script_component.ScriptComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> script_component.ScriptComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.start (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> script_component.ScriptComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> script_component.ScriptComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> script_component.ScriptComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider - **DECLARES_METHOD** -> script_component.ScriptComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- script_component.ScriptComponent - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- script_component.ScriptComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- script_component.ScriptComponent - **IMPORTS** -> Avatar (Runtime module namespace reference)
- script_component.ScriptComponent - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- script_component.ScriptComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- script_component.ScriptComponent.ScriptComponent - **INHERITS** -> BigWorld.StaticScriptComponent (Runtime class __bases__)
- script_component.ScriptComponent.ScriptComponent - **DECLARES_METHOD** -> script_component.ScriptComponent.ScriptComponent._onAvatarReady (Runtime class dictionary)
- script_component.ScriptComponent.ScriptComponent - **DECLARES_PROPERTY** -> script_component.ScriptComponent.ScriptComponent._isAvatarReady (Runtime property descriptor)
- script_component.ScriptComponent.ScriptComponent - **DECLARES_METHOD** -> script_component.ScriptComponent.ScriptComponent.onEnterWorld (Runtime class dictionary)
- script_component.ScriptComponent.ScriptComponent - **DECLARES_METHOD** -> script_component.ScriptComponent.ScriptComponent._ScriptComponent__checkBonusCaps (Runtime class dictionary)
- script_component.ScriptComponent.ScriptComponent - **DECLARES_METHOD** -> script_component.ScriptComponent.ScriptComponent.onLeaveWorld (Runtime class dictionary)
- script_component.ScriptComponent.ScriptComponent - **DECLARES_METHOD** -> script_component.ScriptComponent.ScriptComponent._ScriptComponent__onAvatarReady (Runtime class dictionary)