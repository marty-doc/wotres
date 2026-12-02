# gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Armor and Protection
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter
- **Objects:** 29
- **Updated:** 2026-12-02 11:12:16

## Objects

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/armor_inspector_entry_sub_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ArmorInspectorEntrySubPresenter", 
    "BaseMenuEntrySubPresenter", 
    "EVENT_BUS_SCOPE", 
    "IPrbListener", 
    "VehicleMenuModel", 
    "absolute_import", 
    "armorInspectorConfigSchema", 
    "events", 
    "g_currentVehicle", 
    "g_playerEvents", 
    "showVehicleHubArmor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Python API and Object Model

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ArmorInspectorEntrySubPresenter__configChangeHandler", 
    "_ArmorInspectorEntrySubPresenter__onCameraEnabledChange", 
    "_ArmorInspectorEntrySubPresenter__onPrbEntitySwitched", 
    "_getEvents", 
    "_getListeners", 
    "_getState", 
    "onNavigate"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Python API and Object Model

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter._ArmorInspectorEntrySubPresenter__configChangeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter._ArmorInspectorEntrySubPresenter__onCameraEnabledChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter._ArmorInspectorEntrySubPresenter__onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Python API and Object Model

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter.onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Python API and Object Model

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.BaseMenuEntrySubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BaseMenuEntrySubPresenter__hangarSpace", 
    "_cameraController", 
    "_getMenuEntryState", 
    "_getState", 
    "onNavigate", 
    "packEntry"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Python API and Object Model

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Python API and Object Model

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.BaseMenuEntrySubPresenter._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Python API and Object Model

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Python API and Object Model

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Python API and Object Model

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.IPrbListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.IPrbListener.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.IPrbListener.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.IPrbListener.startPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.IPrbListener.stopPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.VehicleMenuModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BATTLE_NEEDED", 
    "CREW_MEMBERS_RETIRED", 
    "CRITICAL", 
    "DISABLED", 
    "ENABLED", 
    "PRO_BOOST_TOOLTIP_ACTIVE", 
    "PRO_BOOST_TOOLTIP_INCOMPATIBLE_MODE", 
    "PRO_BOOST_TOOLTIP_INCOMPATIBLE_VEHICLE", 
    "PRO_BOOST_TOOLTIP_LOCKED", 
    "PRO_BOOST_TOOLTIP_LOCKED_ACTIVE", 
    "UNAVAILABLE", 
    "WARNING", 
    "_initialize", 
    "getMenuEntries", 
    "getMenuEntriesType", 
    "onNavigate", 
    "setMenuEntries"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.VehicleMenuModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.VehicleMenuModel.getMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.VehicleMenuModel.setMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Python API and Object Model

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.g_playerEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.showVehicleHubArmor

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Python API and Object Model

## Relationships

- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.BaseMenuEntrySubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.BaseMenuEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter._ArmorInspectorEntrySubPresenter__onCameraEnabledChange (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter._ArmorInspectorEntrySubPresenter__onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.ArmorInspectorEntrySubPresenter._ArmorInspectorEntrySubPresenter__configChangeHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.IPrbListener.prbEntity (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.VehicleMenuModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.VehicleMenuModel.getMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.VehicleMenuModel.setMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.VehicleMenuModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)