# gui.battle_control.arena_info.invitations

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.arena_info.invitations
- **Objects:** 95
- **Updated:** 2026-12-02 11:03:54

## Objects

### gui.battle_control.arena_info.invitations

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/arena_info/invitations.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BattleReplay", 
    "CallbackDataNames", 
    "EpicRoster", 
    "IBattleSessionProvider", 
    "INVITATION_TYPE", 
    "ISquadInvitationsHandler", 
    "SendInvitesCtx", 
    "SequenceIDGenerator", 
    "SquadInvitationsFilter", 
    "SquadRoster", 
    "_STATUS", 
    "_SquadInvitationsHandler", 
    "_SquadInvitationsPlayer", 
    "_SquadInvitationsRecorder", 
    "absolute_import", 
    "adisp_process", 
    "createInvitationsHandler", 
    "dependency", 
    "prbInvitesProperty", 
    "zip"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.CallbackDataNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APPLY_ZOOM", 
    "BW_CHAT2_REPLAY_ACTION_RECEIVED_CALLBACK", 
    "CLIENT_VEHICLE_STATE_GROUP", 
    "DYN_SQUAD_ACCEPT_ACTION_NAME", 
    "DYN_SQUAD_REJECT_ACTION_NAME", 
    "DYN_SQUAD_SEND_ACTION_NAME", 
    "GUN_DAMAGE_SOUND", 
    "HIDE_AUTO_AIM_MARKER", 
    "HIDE_BATTLE_HINT", 
    "HINT_CLOSE", 
    "HINT_COMPLETE", 
    "HINT_HIDE", 
    "HINT_ONHIDED", 
    "HINT_SHOW", 
    "MT_CONFIG_CALLBACK", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "SHOW_AUTO_AIM_MARKER", 
    "SHOW_BATTLE_HINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.invitations.EpicRoster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "MAX_VEHICLES", 
    "MIN_VEHICLES", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_info.invitations.EpicRoster.LIMITS_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.EpicRoster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_info.invitations.EpicRoster.SLOT_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.EpicRoster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_info.invitations.IBattleSessionProvider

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Social Features and Communication

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Vehicles

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.invitations.INVITATION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "EPIC", 
    "EVENT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "INVITATION_TYPE_FROM_ARENA_BONUS_TYPE_MAPPING", 
    "LAST_STAND", 
    "MAPBOX", 
    "RANGE", 
    "SQUAD", 
    "TYPES_WITH_EXTRA_DATA", 
    "invitationTypeFromArenaBonusType"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.INVITATION_TYPE.invitationTypeFromArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.INVITATION_TYPE"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.ISquadInvitationsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "accept", 
    "clear", 
    "reject", 
    "send"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.invitations.ISquadInvitationsHandler.accept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.ISquadInvitationsHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.invitations.ISquadInvitationsHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.ISquadInvitationsHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.invitations.ISquadInvitationsHandler.reject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.ISquadInvitationsHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.invitations.ISquadInvitationsHandler.send

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.ISquadInvitationsHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.invitations.SendInvitesCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getComment", 
    "getCooldown", 
    "getPlayerIDs", 
    "getRequestType"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_info.invitations.SendInvitesCtx.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.SendInvitesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_info.invitations.SendInvitesCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.SendInvitesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_info.invitations.SendInvitesCtx.getPlayerIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.SendInvitesCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_info.invitations.SendInvitesCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.SendInvitesCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.arena_info.invitations.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.invitations.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.invitations.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.SquadInvitationsFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_SquadInvitationsFilter__arenaUniqueID", 
    "_SquadInvitationsFilter__isInviteValid", 
    "_SquadInvitationsFilter__isReceivingProhibited", 
    "_SquadInvitationsFilter__isSendingProhibited", 
    "_SquadInvitationsFilter__received", 
    "_SquadInvitationsFilter__sent", 
    "addReceivedInvite", 
    "addSentInvite", 
    "filterReceivedInvites", 
    "filterSentInvites", 
    "isReceivingProhibited", 
    "isSendingProhibited", 
    "setArenaUniqueID", 
    "updatePersonalInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.SquadInvitationsFilter._SquadInvitationsFilter__isInviteValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.SquadInvitationsFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_info.invitations.SquadInvitationsFilter.addReceivedInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.SquadInvitationsFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_info.invitations.SquadInvitationsFilter.addSentInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.SquadInvitationsFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_info.invitations.SquadInvitationsFilter.filterReceivedInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter, added, changed, deleted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.SquadInvitationsFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_info.invitations.SquadInvitationsFilter.filterSentInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter, added, changed, deleted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.SquadInvitationsFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_info.invitations.SquadInvitationsFilter.isReceivingProhibited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.SquadInvitationsFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.SquadInvitationsFilter.isSendingProhibited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.SquadInvitationsFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.SquadInvitationsFilter.setArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.SquadInvitationsFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.SquadInvitationsFilter.updatePersonalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.SquadInvitationsFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.SquadRoster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_info.invitations.SquadRoster.LIMITS_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.SquadRoster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_info.invitations.SquadRoster.SLOT_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.SquadRoster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_info.invitations._STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FORBIDDEN_BY_RECEIVER", 
    "FORBIDDEN_BY_SENDER", 
    "NONE", 
    "RECEIVED_FROM", 
    "RECEIVED_INACTIVE", 
    "SENT_INACTIVE", 
    "SENT_TO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations._SquadInvitationsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SquadInvitationsHandler__getInviteID", 
    "_SquadInvitationsHandler__onSendInviteToSquad", 
    "_SquadInvitationsHandler__sessionProvider", 
    "accept", 
    "clear", 
    "prbInvites", 
    "reject", 
    "send"
  ], 
  "bases": [
    "skeletons.gui.battle_session.ISquadInvitationsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.invitations._SquadInvitationsHandler._SquadInvitationsHandler__getInviteID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID, isCreator, incomingInvites)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.battle_control.arena_info.invitations._SquadInvitationsHandler._SquadInvitationsHandler__onSendInviteToSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.battle_control.arena_info.invitations._SquadInvitationsHandler.accept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.invitations._SquadInvitationsHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.invitations._SquadInvitationsHandler.prbInvites

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.battle_control.arena_info.invitations._SquadInvitationsHandler.reject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.invitations._SquadInvitationsHandler.send

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.invitations._SquadInvitationsPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_SquadInvitationsPlayer__onAccept", 
    "_SquadInvitationsPlayer__onReject", 
    "_SquadInvitationsPlayer__onSend", 
    "clear"
  ], 
  "bases": [
    "gui.battle_control.arena_info.invitations._SquadInvitationsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations._SquadInvitationsPlayer._SquadInvitationsPlayer__onAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsPlayer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations._SquadInvitationsPlayer._SquadInvitationsPlayer__onReject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsPlayer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations._SquadInvitationsPlayer._SquadInvitationsPlayer__onSend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsPlayer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations._SquadInvitationsPlayer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsPlayer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations._SquadInvitationsRecorder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_SquadInvitationsRecorder__idGen", 
    "accept", 
    "reject", 
    "send"
  ], 
  "bases": [
    "gui.battle_control.arena_info.invitations._SquadInvitationsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.arena_info.invitations._SquadInvitationsRecorder.accept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsRecorder"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.arena_info.invitations._SquadInvitationsRecorder.reject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsRecorder"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.arena_info.invitations._SquadInvitationsRecorder.send

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsRecorder"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.arena_info.invitations.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.arena_info.invitations.createInvitationsHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.invitations.prbInvitesProperty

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

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_info.invitations.zip

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.invitations.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.invitations.zip"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.arena_info.invitations - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.battle_control.arena_info.invitations.SquadInvitationsFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.invitations.SquadInvitationsFilter - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.SquadInvitationsFilter.isReceivingProhibited (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SquadInvitationsFilter - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.SquadInvitationsFilter.filterReceivedInvites (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SquadInvitationsFilter - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.SquadInvitationsFilter.setArenaUniqueID (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SquadInvitationsFilter - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.SquadInvitationsFilter.updatePersonalInfo (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SquadInvitationsFilter - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.SquadInvitationsFilter.isSendingProhibited (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SquadInvitationsFilter - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.SquadInvitationsFilter._SquadInvitationsFilter__isInviteValid (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SquadInvitationsFilter - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.SquadInvitationsFilter.addReceivedInvite (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SquadInvitationsFilter - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.SquadInvitationsFilter.filterSentInvites (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SquadInvitationsFilter - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.SquadInvitationsFilter.addSentInvite (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.CallbackDataNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.invitations.prbInvitesProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.battle_control.arena_info.invitations._SquadInvitationsRecorder - **INHERITS** -> gui.battle_control.arena_info.invitations._SquadInvitationsHandler (Runtime class __bases__)
- gui.battle_control.arena_info.invitations._SquadInvitationsRecorder - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations._SquadInvitationsRecorder.send (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsRecorder - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations._SquadInvitationsRecorder.reject (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsRecorder - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations._SquadInvitationsRecorder.accept (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.INVITATION_TYPE - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.INVITATION_TYPE.invitationTypeFromArenaBonusType (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SquadRoster - **INHERITS** -> UnitRoster.BaseUnitRoster (Runtime class __bases__)
- gui.battle_control.arena_info.invitations.SquadRoster - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.SquadRoster.SLOT_TYPE (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SquadRoster - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.SquadRoster.LIMITS_TYPE (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.invitations.zip - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.zip.next (Runtime class dictionary)
- gui.battle_control.arena_info.invitations - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.arena_info.invitations.ISquadInvitationsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.invitations.ISquadInvitationsHandler - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.ISquadInvitationsHandler.send (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.ISquadInvitationsHandler - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.ISquadInvitationsHandler.reject (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.ISquadInvitationsHandler - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.ISquadInvitationsHandler.clear (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.ISquadInvitationsHandler - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.ISquadInvitationsHandler.accept (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsPlayer - **INHERITS** -> gui.battle_control.arena_info.invitations._SquadInvitationsHandler (Runtime class __bases__)
- gui.battle_control.arena_info.invitations._SquadInvitationsPlayer - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations._SquadInvitationsPlayer._SquadInvitationsPlayer__onSend (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsPlayer - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations._SquadInvitationsPlayer._SquadInvitationsPlayer__onAccept (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsPlayer - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations._SquadInvitationsPlayer.clear (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsPlayer - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations._SquadInvitationsPlayer._SquadInvitationsPlayer__onReject (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SendInvitesCtx - **INHERITS** -> gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.battle_control.arena_info.invitations.SendInvitesCtx - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.SendInvitesCtx.getRequestType (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SendInvitesCtx - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.SendInvitesCtx.getComment (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SendInvitesCtx - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.SendInvitesCtx.getPlayerIDs (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SendInvitesCtx - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.SendInvitesCtx.getCooldown (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.invitations.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.invitations.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.battle_control.arena_info.invitations.SequenceIDGenerator - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.SequenceIDGenerator.max (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SequenceIDGenerator - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SequenceIDGenerator - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.SequenceIDGenerator.next (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.invitations.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.battle_control.arena_info.invitations._STATUS - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.arena_info.invitations.EpicRoster - **INHERITS** -> UnitRoster.BaseUnitRoster (Runtime class __bases__)
- gui.battle_control.arena_info.invitations.EpicRoster - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.EpicRoster.SLOT_TYPE (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.EpicRoster - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations.EpicRoster.LIMITS_TYPE (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsHandler - **INHERITS** -> skeletons.gui.battle_session.ISquadInvitationsHandler (Runtime class __bases__)
- gui.battle_control.arena_info.invitations._SquadInvitationsHandler - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations._SquadInvitationsHandler._SquadInvitationsHandler__getInviteID (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsHandler - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations._SquadInvitationsHandler.clear (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsHandler - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.invitations._SquadInvitationsHandler.prbInvites (Runtime property descriptor)
- gui.battle_control.arena_info.invitations._SquadInvitationsHandler - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations._SquadInvitationsHandler.send (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsHandler - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations._SquadInvitationsHandler.accept (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsHandler - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations._SquadInvitationsHandler.reject (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsHandler - **DECLARES_METHOD** -> gui.battle_control.arena_info.invitations._SquadInvitationsHandler._SquadInvitationsHandler__onSendInviteToSquad (Runtime class dictionary)