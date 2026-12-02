# gui.impl.lobby.user_missions.hangar_widget.services.missions_service

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hangar_widget.services.missions_service
- **Objects:** 30
- **Updated:** 2026-12-02 11:13:49

## Objects

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/missions_service.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "Event", 
    "IHangarGuiController", 
    "IMissionsService", 
    "MissionsService", 
    "ServiceEvents", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "umgConfigSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController.IHangarGuiDynamicEconomics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController.IHangarGuiProvidersHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController.IHangarGuiScaleformController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController.IHangarGuiSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController.currentGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController.dynamicEconomics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController.sfController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IMissionsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "finalize", 
    "isVisible", 
    "onMissionsChanged", 
    "startListening", 
    "stopListening"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IMissionsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IMissionsService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IMissionsService.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IMissionsService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IMissionsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IMissionsService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IMissionsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IMissionsService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_MissionsService__hangarGuiCtrl", 
    "_MissionsService__onConfigModelUpdated", 
    "_onMissionsChangedEvent", 
    "finalize", 
    "isVisible", 
    "onPrbEntitySwitched", 
    "startListening", 
    "stopListening"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService", 
    "gui.impl.lobby.user_missions.hangar_widget.services.service_events.ServiceEvents"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService._MissionsService__onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService._onMissionsChangedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ServiceEvents__onAccountBecomeNonPlayer", 
    "_ServiceEvents__onLobbyInited", 
    "startListening", 
    "startServiceEvents", 
    "stopListening", 
    "stopServiceEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents._ServiceEvents__onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents._ServiceEvents__onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents.startServiceEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents.stopServiceEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_service.g_playerEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController.sfController (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.services.service_events.ServiceEvents (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService._onMissionsChangedEvent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.MissionsService._MissionsService__onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IMissionsService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IMissionsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IMissionsService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IMissionsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IMissionsService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IMissionsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IMissionsService.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IMissionsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.IMissionsService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents._ServiceEvents__onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents.stopServiceEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents.startServiceEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service.ServiceEvents._ServiceEvents__onLobbyInited (Runtime class dictionary)