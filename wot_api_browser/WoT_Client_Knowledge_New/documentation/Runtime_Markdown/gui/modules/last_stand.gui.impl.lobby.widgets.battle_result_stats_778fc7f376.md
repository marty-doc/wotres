# last_stand.gui.impl.lobby.widgets.battle_result_stats

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.widgets.battle_result_stats
- **Objects:** 294
- **Updated:** 2026-12-02 11:21:08

## Objects

### last_stand.gui.impl.lobby.widgets.battle_result_stats

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/battle_result_stats.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "BackportContextMenuWindow", 
    "BattleResultStats", 
    "CallbackDelayer", 
    "ColumnEnum", 
    "DEATH_REASON_ALIVE", 
    "EventStatsTeamMemberModel", 
    "EventStatsViewModel", 
    "IBattleResultsService", 
    "IGlobalListener", 
    "ILSController", 
    "ILobbyContext", 
    "IPlatoonController", 
    "LS_CM_HANDLER_TYPE", 
    "MessengerStorageDescriptor", 
    "PRB_INVITE_STATE", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PROTO_TYPE", 
    "PrbAction", 
    "R", 
    "SharedUserEntity", 
    "TeamMemberBanType", 
    "USER_TAG", 
    "UserClanInfo", 
    "UserEntityScope", 
    "UsersStorage", 
    "VEHICLE_TAGS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowStatus", 
    "_CHECK_FRIEND_TIMEOUT", 
    "_DEFAULT_CONTEXT_MENU_PLAYER_ID", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "createContextMenuData", 
    "dependency", 
    "g_messengerEvents", 
    "logging", 
    "prbInvitesProperty", 
    "proto_getter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BackportContextMenuWindow__appLoader", 
    "_BackportContextMenuWindow__contextMenuData", 
    "_BackportContextMenuWindow__contextMenuHideHandler", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_BattleResultStats__canCreateSquad", 
    "_BattleResultStats__checkFriendOnDelay", 
    "_BattleResultStats__checkUserStatusUpdate", 
    "_BattleResultStats__fillViewModel", 
    "_BattleResultStats__isFriend", 
    "_BattleResultStats__isPlayerInIgnoreList", 
    "_BattleResultStats__isPlayerInSquad", 
    "_BattleResultStats__isRequestFriendSent", 
    "_BattleResultStats__isRequestSquadSent", 
    "_BattleResultStats__makeTeamMemberModel", 
    "_BattleResultStats__onStatusChangedContextMenu", 
    "_BattleResultStats__setColumns", 
    "_BattleResultStats__setStatusPlatoonRequestSent", 
    "_BattleResultStats__updateView", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addEventListeners", 
    "_finalize", 
    "_onLoading", 
    "_onMembersSquadUpdate", 
    "_onSentInviteListModified", 
    "_onUserActionReceived", 
    "_onUserStatusUpdated", 
    "_removeEventListeners", 
    "_removeFromBlacklist", 
    "_sendFriendRequest", 
    "_sendPlatoonInvitation", 
    "battleResults", 
    "createContextMenu", 
    "lobbyContext", 
    "lsCtrl", 
    "platoonCtrl", 
    "prbInvites", 
    "proto", 
    "usersStorage", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__checkFriendOnDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication, Timers and Scheduling

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__checkUserStatusUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__isFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__isPlayerInIgnoreList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__isPlayerInSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__isRequestFriendSent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__isRequestSquadSent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__makeTeamMemberModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, playerVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__onStatusChangedContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, windowStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__setColumns

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__setStatusPlatoonRequestSent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__updateView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._addEventListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._onMembersSquadUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._onSentInviteListModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, added, changed, deleted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, user, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._onUserStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._removeEventListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._removeFromBlacklist

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._sendFriendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._sendPlatoonInvitation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats.prbInvites

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer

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

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Damage and Destruction, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ColumnEnum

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ColumnEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ColumnEnum"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.DEATH_REASON_ALIVE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsBlacklisted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsFriendRequestSent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsInFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsPlatoonRequestCanMade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsPlatoonRequestInSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsPlatoonRequestSent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsBlacklisted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsFriendRequestSent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsInFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsPlatoonRequestCanMade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsPlatoonRequestInSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsPlatoonRequestSent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel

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

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.columnSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.getClientArenaIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel"
}

**Additional Topics:** Battle Logic

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.getColumnSettingsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.getContextMenuPlayerId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.getTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.getTeamType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.setClientArenaIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel"
}

**Additional Topics:** Battle Logic

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.setContextMenuPlayerId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.setTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.LS_CM_HANDLER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LS_BATTLE_RESULTS", 
    "TANK_SETUP_LS_HANGAR_CONSUMABLE_SLOT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.battle_result_stats.MessengerStorageDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### last_stand.gui.impl.lobby.widgets.battle_result_stats.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.MessengerStorageDescriptor"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### last_stand.gui.impl.lobby.widgets.battle_result_stats.PRB_INVITE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ACCEPTED", 
    "DECLINED", 
    "ERROR", 
    "EXPIRED", 
    "OLD_MAPPING", 
    "PENDING", 
    "POSTPONED", 
    "REVOKED", 
    "getFromNewState", 
    "getFromOldState"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.widgets.battle_result_stats.PRB_INVITE_STATE.getFromNewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.PRB_INVITE_STATE"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.widgets.battle_result_stats.PRB_INVITE_STATE.getFromOldState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.PRB_INVITE_STATE"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.widgets.battle_result_stats.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.PREBATTLE_ACTION_NAME"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.PROTO_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_gos", 
    "clear", 
    "getGOS", 
    "isOnline", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.LobbyUserEntity"
  ]
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity.getGOS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity.isOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.TeamMemberBanType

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.TeamMemberBanType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.TeamMemberBanType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "abbrev", 
    "clear", 
    "dbID", 
    "isInClan", 
    "role", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo.isInClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UserEntityScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.VEHICLE_TAGS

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewFlags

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

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewFlags"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl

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

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings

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

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings"
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats.WindowStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.lobby.widgets.battle_result_stats._CHECK_FRIEND_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication, Timers and Scheduling

### last_stand.gui.impl.lobby.widgets.battle_result_stats._DEFAULT_CONTEXT_MENU_PLAYER_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats._logger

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### last_stand.gui.impl.lobby.widgets.battle_result_stats.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### last_stand.gui.impl.lobby.widgets.battle_result_stats.createContextMenuData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.widgets.battle_result_stats.prbInvitesProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### last_stand.gui.impl.lobby.widgets.battle_result_stats.proto_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.battle_result_stats.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.battle_result_stats.proto_getter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewFlags - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewFlags.getViewType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.getResultsVO (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.requestResults (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.requestEmblem (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.postResult (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.LS_CM_HANDLER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getEmptyGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.reduce (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.all (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getGroupsDict (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getUser (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.removeUser (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.isGroupEmpty (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage._getServerRevKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.removeTags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.markAsBreaker (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getOpenedGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.setOpenedGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.setUser (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.setClanMembersList (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.clearBreakers (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.isClanMember (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getUserGuiType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage._getCachedData (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage._setCachedData (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.addUser (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getList (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.switch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.isGroupExists (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UsersStorage.addEmptyGroup (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.VEHICLE_TAGS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo.isInClan (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.UserClanInfo.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel - **INHERITS** -> last_stand.gui.impl.gen.view_models.views.common.base_team_member_model.BaseTeamMemberModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsFriendRequestSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsPlatoonRequestSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsInFriendList (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsFriendRequestSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsPlatoonRequestInSquad (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsPlatoonRequestCanMade (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsPlatoonRequestSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsPlatoonRequestCanMade (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsPlatoonRequestInSquad (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsInFriendList (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.setIsBlacklisted (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsTeamMemberModel.getIsBlacklisted (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.PRB_INVITE_STATE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.PRB_INVITE_STATE - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.PRB_INVITE_STATE.getFromOldState (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.PRB_INVITE_STATE - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.PRB_INVITE_STATE.getFromNewState (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.prbInvitesProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG.filterSharedTags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.MessengerStorageDescriptor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.MessengerStorageDescriptor.get (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer.delayCallback (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer.destroy (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.CallbackDelayer.stopCallback (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity - **INHERITS** -> messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity.isOnline (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity.getGOS (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.SharedUserEntity.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.UserEntityScope - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats - **IMPORTS** -> logging (Runtime module namespace reference)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BackportContextMenuWindow._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isInCoolDown (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPrbEntity (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isInSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getSquadManStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.canStartSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.cancelSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.createPlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.destroyUI (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.leavePlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isInQueue (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.startSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getChannelController (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPopoverParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.setPopoverParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.isInPlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getPermissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getFunctionalState (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.IPlatoonController.getQueueType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ColumnEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ColumnEnum - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ColumnEnum._member_type_ (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.PREBATTLE_TYPE - **INHERITS** -> constants.PREBATTLE_TYPE (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.PREBATTLE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.sharedLayoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.layoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.flags (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.proxy (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewSettings.model (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createPopOver (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createContextMenuContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._getPopOverLayer (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.getColumnSettingsType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.getClientArenaIdx (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.columnSettings (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.getTeamType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.setContextMenuPlayerId (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.setTeam (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.getContextMenuPlayerId (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.getTeam (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.EventStatsViewModel.setClientArenaIdx (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__isPlayerInSquad (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__isFriend (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._onUserStatusUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__checkUserStatusUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__isRequestFriendSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._removeEventListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._sendFriendRequest (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._onUserActionReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__isRequestSquadSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__setStatusPlatoonRequestSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__makeTeamMemberModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._onMembersSquadUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__canCreateSquad (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._addEventListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__onStatusChangedContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__fillViewModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__checkFriendOnDelay (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._sendPlatoonInvitation (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats.prbInvites (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._onSentInviteListModified (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__updateView (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._removeFromBlacklist (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__setColumns (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.BattleResultStats._BattleResultStats__isPlayerInIgnoreList (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.proto_getter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.proto_getter.get (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.TeamMemberBanType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.TeamMemberBanType - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.TeamMemberBanType._member_type_ (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getCredentials (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getRegionCode (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getServerSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isAccountComplete (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getPeripheryName (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.setCredentials (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.setServerSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.setAccountComplete (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getBattlesCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.getGuiCtx (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.collectUiStats (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.battle_result_stats.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)