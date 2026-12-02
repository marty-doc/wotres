# last_stand.gui.battle_control.controllers.voip_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/last_stand.gui.battle_control.controllers.voip_ctrl
- **Objects:** 80
- **Updated:** 2026-12-02 11:20:29

## Objects

### last_stand.gui.battle_control.controllers.voip_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/battle_control/controllers/voip_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "ACTION_MESSAGE_TYPE", 
    "ARENA_BONUS_TYPE_IDS", 
    "ARENA_PERIOD", 
    "AccountSettingsKeys", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "ClientActionMessage", 
    "CommandMapping", 
    "IBattleSessionProvider", 
    "ILSVOIPController", 
    "IS_CHINA", 
    "Keys", 
    "LSVOIPController", 
    "R", 
    "REQUEST_COOLDOWN", 
    "VOIP", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "event_dispatcher", 
    "g_messengerEvents", 
    "getKey", 
    "logging", 
    "ls_account_settings", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.ACTION_MESSAGE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMMENDATIONS", 
    "DYN_SQUAD", 
    "ERROR", 
    "FAIRPLAY_WARNING", 
    "PLAYER", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.ARENA_PERIOD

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.AccountSettingsKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AMMO_PANEL_PRESET", 
    "AWARD_UNLOCK_LEVELS", 
    "CAROUSEL_FILTER_DEF", 
    "CHAT_FIRST_SEEN", 
    "EVENT_KEY", 
    "FAVORITES_VEHICLE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_EVENT_NEW", 
    "IS_VOIP_IN_BATTLE_ACTIVATED", 
    "META_INTRO_VIEW_SHOWED", 
    "PERSISTENT_EVENT_KEY", 
    "PROMO_SCREEN_SHOWED", 
    "SELECTED_LEVEL", 
    "SOUND", 
    "STORY_POINT_VOICEOVER_MUTED", 
    "UNLOCK_LEVELS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.battle_control.controllers.voip_ctrl.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getMessage", 
    "getType", 
    "setMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatMessage"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage.setMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider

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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "isJoined", 
    "isTeamChannelAvailable", 
    "isTeamVoipEnabled", 
    "isVoipEnabled", 
    "isVoipSupported", 
    "toggleChannelConnection"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.isJoined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.isTeamChannelAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.isTeamVoipEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.isVoipEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.isVoipSupported

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.toggleChannelConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### last_stand.gui.battle_control.controllers.voip_ctrl.IS_CHINA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_LSVOIPController__clearCooldown", 
    "_LSVOIPController__cooldownCallback", 
    "_LSVOIPController__isPlayerInSquad", 
    "_LSVOIPController__isSoloPlayer", 
    "_LSVOIPController__isTeamChannelAvailable", 
    "_LSVOIPController__messageShown", 
    "_LSVOIPController__onChannelAvailable", 
    "_LSVOIPController__processInfoMessages", 
    "_LSVOIPController__restoreChannelState", 
    "_LSVOIPController__sessionProvider", 
    "_LSVOIPController__subscribe", 
    "_LSVOIPController__tryActivateVOIP", 
    "_LSVOIPController__tryShowInfoMessages", 
    "_LSVOIPController__unsubscribe", 
    "arenaLoadCompleted", 
    "getControllerID", 
    "isJoined", 
    "isTeamChannelAvailable", 
    "isTeamVoipEnabled", 
    "isVoipEnabled", 
    "isVoipSupported", 
    "startControl", 
    "stopControl", 
    "toggleChannelConnection", 
    "toggleMute", 
    "voipManager"
  ], 
  "bases": [
    "last_stand.gui.battle_control.interfaces.ILSVOIPController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__clearCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__isPlayerInSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__isSoloPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__onChannelAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__processInfoMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__restoreChannelState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__tryActivateVOIP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__tryShowInfoMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.isJoined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.isTeamChannelAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.isTeamVoipEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.isVoipEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.isVoipSupported

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.toggleChannelConnection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Networking and Protocols

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.toggleMute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isMuted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.voipManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl.REQUEST_COOLDOWN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 86, 
  "attribute_names": [
    "ABILITIES", 
    "ANONYMIZER", 
    "APPLY_ADDITIONAL_XP", 
    "BADGES", 
    "BLUEPRINTS_CONVERT_SALE", 
    "BPF_COMMAND", 
    "BPF_SEEN", 
    "BUY_BATTLE_PASS", 
    "BUY_BATTLE_PASS_LEVELS", 
    "CALL_GM_METHOD", 
    "CHANGE_EVENT_ENQUEUE_DATA", 
    "CLIENT_LOG_UX_DATA_COOLDOWN", 
    "CLIENT_LOG_XMPP_DATA_COOLDOWN", 
    "CMD_BUY_VEHICLE", 
    "CMD_CHALLENGES_CHEAT", 
    "CMD_CHALLENGE_ACTIVATE", 
    "CMD_CHALLENGE_RESTART", 
    "CMD_CHALLENGE_SURRENDER", 
    "CMD_EASY_TANK_EQUIP_APPLY", 
    "CMD_EQUIP_OPT_DEVS_SEQUENCE", 
    "CMD_EQUIP_TMAN", 
    "CMD_EXCHANGE", 
    "CMD_FREE_XP_CONV", 
    "CMD_PET_SYSTEM_ADD_SYNERGY", 
    "CMD_PET_SYSTEM_BUY_PET", 
    "CMD_PET_SYSTEM_INTERACT_WITH_EVENT", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET_BONUS", 
    "CMD_PET_SYSTEM_SELECT_PET_NAME", 
    "CMD_PET_SYSTEM_SELECT_PET_STATE_BEHAVIOR", 
    "CMD_REMOVE_ONBOARDING", 
    "CMD_SELLING", 
    "CMD_TMAN_RESTORE", 
    "COMPLEX_OPERATION", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "DISMOUNT_ENHANCEMENT", 
    "EQUIP_ENHANCEMENT", 
    "EQUIP_OPTDEV", 
    "FILL_ALL_TANKMEN_SKILLS", 
    "FLUSH_RELATIONS", 
    "FL_REWARD", 
    "GM_KEEP_ALIVE", 
    "LOOTBOX", 
    "LOOTBOX_REROLL", 
    "MAKE_DENUNCIATION", 
    "MAPS_TRAINING_INITIAL_CONFIGURATION", 
    "NATION_CHANGE", 
    "PAWN_FREE_AWARD_LIST", 
    "PLAYERS_GLOBAL_RATING", 
    "PLAYER_CLAN_INFO", 
    "PLAYER_DOSSIER", 
    "PLAYER_GLOBAL_RATING", 
    "POST_PROGRESSION_BASE", 
    "POST_PROGRESSION_CELL", 
    "PREBATTLE_CREATION", 
    "PREBATTLE_INVITES", 
    "PREBATTLE_JOIN", 
    "PREBATTLE_NOT_READY", 
    "PREBATTLE_TEAM_NOT_READY", 
    "PREFERRED_MAPS", 
    "RECEIVE_OFFER_GIFT", 
    "RECEIVE_OFFER_GIFT_MULTIPLE", 
    "REPAIR_VEHICLE", 
    "REQUEST_CHAT_TOKEN", 
    "REQUEST_TOKEN", 
    "REQUEST_WEB_TOKEN", 
    "RESET_ALL_TANKMEN_SKILLS", 
    "RUN_QUEST", 
    "SEND_INVITATION_COOLDOWN", 
    "SET_ACHIEVEMENTS20_LAYOUT", 
    "SET_OFFER_BANNER_SEEN", 
    "SET_VIVOX_PRESENCE", 
    "SINGLE_TOKEN", 
    "SYNC_GIFTS", 
    "TANKMAN_RESPECIALIZE", 
    "UNIT_BROWSER_REFRESH", 
    "UNIT_CHANGE_FLAGS", 
    "UNIT_SET_READY", 
    "UNIT_UPDATE_EXTRAS", 
    "UPDATE_IN_BATTLE_PLAYER_RELATIONS", 
    "VEHICLE_BAN_SELECTION", 
    "VEHICLE_IN_BATTLE_SWITCH", 
    "WATCH_REPLAY"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.voip_ctrl._logger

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### last_stand.gui.battle_control.controllers.voip_ctrl.getKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

## Relationships

- last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage - **INHERITS** -> messenger.proto.interfaces.IChatMessage (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage.getMessage (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage.setMessage (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage.getType (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.AccountSettingsKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.voip_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.voip_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- last_stand.gui.battle_control.controllers.voip_ctrl - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.voip_ctrl - **IMPORTS** -> gui.battle_control.event_dispatcher (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.voip_ctrl - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.voip_ctrl - **IMPORTS** -> VOIP (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.voip_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController - **INHERITS** -> last_stand.gui.battle_control.interfaces.ILSVOIPController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__tryActivateVOIP (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.isTeamChannelAvailable (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__restoreChannelState (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__tryShowInfoMessages (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.isTeamVoipEnabled (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__isPlayerInSquad (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__onChannelAvailable (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.arenaLoadCompleted (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.getControllerID (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__isSoloPlayer (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.isVoipSupported (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__clearCooldown (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__processInfoMessages (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__subscribe (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.isJoined (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.voipManager (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__unsubscribe (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.startControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.stopControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.toggleChannelConnection (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.isVoipEnabled (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.toggleMute (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl - **IMPORTS** -> last_stand.gui.ls_account_settings (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.voip_ctrl.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.voip_ctrl.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.voip_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.isJoined (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.isTeamChannelAvailable (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.isTeamVoipEnabled (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.toggleChannelConnection (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.isVoipSupported (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.isVoipEnabled (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl - **IMPORTS** -> Keys (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.voip_ctrl.ACTION_MESSAGE_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.voip_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)