# last_stand.gui.impl.lobby.widgets.event_stats

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.widgets.event_stats
- **Objects:** 144
- **Updated:** 2026-12-02 11:21:09

## Objects

### last_stand.gui.impl.lobby.widgets.event_stats

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/event_stats.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "ColumnEnum", 
    "EventStats", 
    "EventStatsTeamMemberModel", 
    "EventStatsViewModel", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "LSTeamInfoStatsComponent", 
    "R", 
    "TeamMemberBanType", 
    "VEHICLE_BATTLE_TYPES_ORDER_INDICES", 
    "VEHICLE_TAGS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "logging", 
    "replaceNoneKwargsModel", 
    "toUpper"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.ARENA_PERIOD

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.ColumnEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ASSIST", 
    "BLOCKED", 
    "DAMAGE", 
    "KEYS", 
    "KILLS", 
    "PLACE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.ColumnEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ColumnEnum"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_EventStats__createTeamMember", 
    "_EventStats__onArenaPeriodChange", 
    "_EventStats__sortTeammates", 
    "_EventStats__updateStats", 
    "_EventStats__updateStatsOnChangeParams", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "_onLoading", 
    "_onTeamLivesUpdated", 
    "_subscribe", 
    "_unsubscribe", 
    "_updateColumns", 
    "addVehicleInfo", 
    "invalidateArenaInfo", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesStats", 
    "sessionProvider", 
    "updateVehiclesInfo", 
    "updateVehiclesStats", 
    "vehicleStats", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats._EventStats__createTeamMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats._EventStats__onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats._EventStats__sortTeammates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userVOs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats._EventStats__updateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats._EventStats__updateStatsOnChangeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwars)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats._onTeamLivesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats._updateColumns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Security and Validation

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Security and Validation, Vehicles

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Security and Validation, Vehicles

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats.vehicleStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats"
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getIsBlacklisted", 
    "getIsFriendRequestSent", 
    "getIsInFriendList", 
    "getIsPlatoonRequestCanMade", 
    "getIsPlatoonRequestInSquad", 
    "getIsPlatoonRequestSent", 
    "setIsBlacklisted", 
    "setIsFriendRequestSent", 
    "setIsInFriendList", 
    "setIsPlatoonRequestCanMade", 
    "setIsPlatoonRequestInSquad", 
    "setIsPlatoonRequestSent"
  ], 
  "bases": [
    "last_stand.gui.impl.gen.view_models.views.common.base_team_member_model.BaseTeamMemberModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsBlacklisted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsFriendRequestSent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsInFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsPlatoonRequestCanMade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsPlatoonRequestInSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsPlatoonRequestSent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsBlacklisted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsFriendRequestSent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsInFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsPlatoonRequestCanMade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsPlatoonRequestInSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsPlatoonRequestSent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "columnSettings", 
    "getClientArenaIdx", 
    "getColumnSettingsType", 
    "getContextMenuPlayerId", 
    "getTeam", 
    "getTeamType", 
    "onPlayerClick", 
    "onRemoveFromBlacklist", 
    "onSendFriendRequest", 
    "onSendPlatoonInvitation", 
    "setClientArenaIdx", 
    "setContextMenuPlayerId", 
    "setTeam"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.columnSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.getClientArenaIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.getColumnSettingsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.getContextMenuPlayerId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.getTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.getTeamType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.setClientArenaIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.setContextMenuPlayerId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.setTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "addVehicleInfo", 
    "getCtrlScope", 
    "invalidateArenaInfo", 
    "invalidateFogOfWarEnabledFlag", 
    "invalidateFogOfWarHiddenVehiclesFlag", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "updatePriorityChatCommand", 
    "updateTriggeredChatCommands", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IContactsController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.updatePriorityChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, chatCommand, durationMS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.updateTriggeredChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatCommands, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Security and Validation

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Replays and Battle Recording

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_getValue", 
    "getAssist", 
    "getBlocked", 
    "getDamage", 
    "getInstance", 
    "getTeamHealth", 
    "getTeamSouls", 
    "onDestroy", 
    "set_assist", 
    "set_blocked", 
    "set_damage", 
    "set_teamHealth"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent"
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getAssist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent"
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent"
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent"
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent"
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getTeamHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent"
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getTeamSouls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent"
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent"
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.set_assist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent"
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.set_blocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent"
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.set_damage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent"
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.set_teamHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent"
}

### last_stand.gui.impl.lobby.widgets.event_stats.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Events and Handlers, Resources and Configuration

### last_stand.gui.impl.lobby.widgets.event_stats.TeamMemberBanType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BANNED", 
    "NOTBANNED", 
    "WARNED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.TeamMemberBanType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.TeamMemberBanType"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.VEHICLE_TAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.lobby.widgets.event_stats.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewFlags"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings"
}

### last_stand.gui.impl.lobby.widgets.event_stats._logger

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### last_stand.gui.impl.lobby.widgets.event_stats.g_playerEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.event_stats.toUpper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (string)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

## Relationships

- last_stand.gui.impl.lobby.widgets.event_stats.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewFlags - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.ViewFlags.getViewType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStats.updateVehiclesInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStats._onTeamLivesUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStats._EventStats__onArenaPeriodChange (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStats.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStats._EventStats__createTeamMember (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStats.invalidateVehicleStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStats.invalidateArenaInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStats._EventStats__updateStatsOnChangeParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStats.vehicleStats (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStats._updateColumns (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStats._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStats._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStats._EventStats__updateStats (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStats._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStats.updateVehiclesStats (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStats._subscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStats.invalidateVehiclesStats (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStats._EventStats__sortTeammates (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStats.addVehicleInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- last_stand.gui.impl.lobby.widgets.event_stats.VEHICLE_TAGS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel - **INHERITS** -> last_stand.gui.impl.gen.view_models.views.common.base_team_member_model.BaseTeamMemberModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsFriendRequestSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsPlatoonRequestSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsInFriendList (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsFriendRequestSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsPlatoonRequestInSquad (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsPlatoonRequestCanMade (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsPlatoonRequestSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsPlatoonRequestCanMade (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsPlatoonRequestInSquad (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsInFriendList (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsBlacklisted (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsBlacklisted (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getAssist (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getTeamHealth (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getInstance (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.set_teamHealth (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.set_blocked (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.set_damage (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getBlocked (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent._getValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getDamage (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.set_assist (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getTeamSouls (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats - **IMPORTS** -> logging (Runtime module namespace reference)
- last_stand.gui.impl.lobby.widgets.event_stats - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- last_stand.gui.impl.lobby.widgets.event_stats - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.widgets.event_stats.ColumnEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.ColumnEnum - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.ColumnEnum._member_type_ (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.sharedLayoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.layoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.flags (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.proxy (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.model (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createPopOver (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createContextMenuContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._getPopOverLayer (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.getColumnSettingsType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.getClientArenaIdx (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.columnSettings (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.getTeamType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.setContextMenuPlayerId (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.setTeam (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.getContextMenuPlayerId (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.getTeam (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.setClientArenaIdx (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.TeamMemberBanType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.TeamMemberBanType - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.event_stats.TeamMemberBanType._member_type_ (Runtime class dictionary)