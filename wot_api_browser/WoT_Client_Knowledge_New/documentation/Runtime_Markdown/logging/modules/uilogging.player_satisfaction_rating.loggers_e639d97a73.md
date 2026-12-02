# uilogging.player_satisfaction_rating.loggers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Logging and Diagnostics
- **Identifier:** REPL://module/uilogging.player_satisfaction_rating.loggers
- **Objects:** 83
- **Updated:** 2026-12-02 11:23:15

## Objects

### uilogging.player_satisfaction_rating.loggers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/player_satisfaction_rating/loggers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ARENA_PERIOD_TO_KEY", 
    "BattleResponseLogger", 
    "BattleTeamStatsViewLogger", 
    "BigWorld", 
    "Enum", 
    "FEATURE", 
    "IBattleSessionProvider", 
    "InBattleContextMenuLogger", 
    "InviteToPlatoonLogger", 
    "KeyboardShortcutLogger", 
    "MIN_VIEW_TIME", 
    "MetricsLogger", 
    "NO_MIN_VIEW_TIME", 
    "POST_BATTLE_CM_ACTION_TO_PLAYER_SATISFACTION_CM_ACTION", 
    "PlayerSatisfactionRatingCMActions", 
    "PlayerSatisfactionRatingInfoKeys", 
    "PlayerSatisfactionRatingKeys", 
    "PlayerSatisfactionRatingLogActions", 
    "PlayerSatisfactionRatingRadialMenuActions", 
    "PlayerSatisfactionRatingViewLogger", 
    "PlayerSatisfationRatingInviteSource", 
    "PostBattleContextMenuLogger", 
    "RADIAL_MENU_ACTIONS_TO_LOGGING_ACTIONS", 
    "RadialMenuLogger", 
    "TYPE_CHECKING", 
    "_logger", 
    "_serializeAdditionalInfo", 
    "absolute_import", 
    "dependency", 
    "json", 
    "logging", 
    "noexcept"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.BattleResponseLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_response", 
    "_sessionProvider", 
    "onViewFinalize", 
    "setResponse"
  ], 
  "bases": [
    "uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.BattleResponseLogger.onViewFinalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.BattleResponseLogger"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### uilogging.player_satisfaction_rating.loggers.BattleResponseLogger.setResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.BattleResponseLogger"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.BattleTeamStatsViewLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_sessionProvider", 
    "onViewFinalize"
  ], 
  "bases": [
    "uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### uilogging.player_satisfaction_rating.loggers.BattleTeamStatsViewLogger.onViewFinalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.BattleTeamStatsViewLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### uilogging.player_satisfaction_rating.loggers.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.Enum"
}

**Additional Topics:** Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.Enum"
}

**Additional Topics:** Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.FEATURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_rating

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### uilogging.player_satisfaction_rating.loggers.InBattleContextMenuLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_contextMenuAction", 
    "_sessionProvider", 
    "onViewFinalize", 
    "setContextMenuAction"
  ], 
  "bases": [
    "uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### uilogging.player_satisfaction_rating.loggers.InBattleContextMenuLogger.onViewFinalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.InBattleContextMenuLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### uilogging.player_satisfaction_rating.loggers.InBattleContextMenuLogger.setContextMenuAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.InBattleContextMenuLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### uilogging.player_satisfaction_rating.loggers.InviteToPlatoonLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_serializeShortAdditionalInfo", 
    "_sessionProvider", 
    "logPlatoonInvite"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### uilogging.player_satisfaction_rating.loggers.InviteToPlatoonLogger._serializeShortAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.InviteToPlatoonLogger"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### uilogging.player_satisfaction_rating.loggers.InviteToPlatoonLogger.logPlatoonInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.InviteToPlatoonLogger"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### uilogging.player_satisfaction_rating.loggers.KeyboardShortcutLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_sessionProvider", 
    "logKeyboardShortcutAction"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Controls and Input, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.KeyboardShortcutLogger.logKeyboardShortcutAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.KeyboardShortcutLogger"
}

**Additional Topics:** Controls and Input, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.MIN_VIEW_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.player_satisfaction_rating.loggers.MetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.MetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.MetricsLogger"
}

### uilogging.player_satisfaction_rating.loggers.MetricsLogger.logOnce

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.MetricsLogger.stopAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.NO_MIN_VIEW_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingCMActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BLACKLIST", 
    "COMMENDATION", 
    "COMPLAIN", 
    "CREATE_PLATOON", 
    "CREATE_UNIT", 
    "FRIEND_ACTION", 
    "NO_ACTION", 
    "SEND_MESSAGE", 
    "UNTRACKED_ACTION", 
    "VOICE_MESSAGES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingCMActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingCMActions"
}

**Additional Topics:** Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingInfoKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ARENA_ID_KEY", 
    "BATTLE_PHASE_KEY", 
    "IS_ALIVE_KEY", 
    "PHASE_TIME_KEY", 
    "PREBATTLE_ID_KEY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_GUI", 
    "COMMAND_WHEEL", 
    "CONTEXT_MENU", 
    "CREATE_PLATOON", 
    "HOT_KEY", 
    "RESPONSE", 
    "TEAM_SCORE_TAB", 
    "TEAM_VIEW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingKeys"
}

**Additional Topics:** Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingLogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CLICK", 
    "OPENED", 
    "VIEWED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingLogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingLogActions"
}

**Additional Topics:** Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingRadialMenuActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "HELP_ASKED", 
    "HELP_PROVIDE", 
    "NO_ACTION", 
    "RETREAT", 
    "THANK_YOU", 
    "UNTRACKED_ACTION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingRadialMenuActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingRadialMenuActions"
}

**Additional Topics:** Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_PlayerSatisfactionRatingViewLogger__minViewTime", 
    "_item", 
    "_viewParent", 
    "onViewFinalize", 
    "onViewInitialize"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger.onViewFinalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger.onViewInitialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.player_satisfaction_rating.loggers.PlayerSatisfationRatingInviteSource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "FULL_STATS_VIEW", 
    "IN_BATTLE_GUI"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### uilogging.player_satisfaction_rating.loggers.PostBattleContextMenuLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_contextMenuAction", 
    "onViewFinalize", 
    "setContextMenuAction"
  ], 
  "bases": [
    "uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### uilogging.player_satisfaction_rating.loggers.PostBattleContextMenuLogger.onViewFinalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.PostBattleContextMenuLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### uilogging.player_satisfaction_rating.loggers.PostBattleContextMenuLogger.setContextMenuAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.PostBattleContextMenuLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### uilogging.player_satisfaction_rating.loggers.RadialMenuLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_radialMenuAction", 
    "_sessionProvider", 
    "onViewFinalize", 
    "setRadialMenuAction"
  ], 
  "bases": [
    "uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.RadialMenuLogger.onViewFinalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.RadialMenuLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface

### uilogging.player_satisfaction_rating.loggers.RadialMenuLogger.setRadialMenuAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.loggers.RadialMenuLogger"
}

**Additional Topics:** Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers._logger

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

**Additional Topics:** Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers._serializeAdditionalInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sessionProvider)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### uilogging.player_satisfaction_rating.loggers.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- uilogging.player_satisfaction_rating.loggers.BattleResponseLogger - **INHERITS** -> uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.BattleResponseLogger - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.BattleResponseLogger.onViewFinalize (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.BattleResponseLogger - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.BattleResponseLogger.setResponse (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.PostBattleContextMenuLogger - **INHERITS** -> uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.PostBattleContextMenuLogger - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.PostBattleContextMenuLogger.onViewFinalize (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.PostBattleContextMenuLogger - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.PostBattleContextMenuLogger.setContextMenuAction (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_PROPERTY** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.dynamic (Runtime property descriptor)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_PROPERTY** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.battleCache (Runtime property descriptor)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_PROPERTY** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.start (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.exit (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_PROPERTY** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.stop (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_PROPERTY** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.shared (Runtime property descriptor)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_PROPERTY** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.invitations (Runtime property descriptor)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.getCtx (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingCMActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingCMActions - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingCMActions._member_type_ (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.PlayerSatisfationRatingInviteSource - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingRadialMenuActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingRadialMenuActions - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingRadialMenuActions._member_type_ (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.InBattleContextMenuLogger - **INHERITS** -> uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.InBattleContextMenuLogger - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.InBattleContextMenuLogger.onViewFinalize (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.InBattleContextMenuLogger - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.InBattleContextMenuLogger.setContextMenuAction (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.InviteToPlatoonLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.InviteToPlatoonLogger - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.InviteToPlatoonLogger.logPlatoonInvite (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.InviteToPlatoonLogger - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.InviteToPlatoonLogger._serializeShortAdditionalInfo (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.RadialMenuLogger - **INHERITS** -> uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.RadialMenuLogger - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.RadialMenuLogger.setRadialMenuAction (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.RadialMenuLogger - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.RadialMenuLogger.onViewFinalize (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers - **IMPORTS** -> logging (Runtime module namespace reference)
- uilogging.player_satisfaction_rating.loggers.KeyboardShortcutLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.KeyboardShortcutLogger - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.KeyboardShortcutLogger.logKeyboardShortcutAction (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger.onViewFinalize (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger.onViewInitialize (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.MetricsLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.MetricsLogger.log (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.Enum - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.Enum._member_type_ (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.Enum - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.Enum._convert (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingInfoKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- uilogging.player_satisfaction_rating.loggers - **IMPORTS** -> json (Runtime module namespace reference)
- uilogging.player_satisfaction_rating.loggers.BattleTeamStatsViewLogger - **INHERITS** -> uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.BattleTeamStatsViewLogger - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.BattleTeamStatsViewLogger.onViewFinalize (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingLogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingLogActions - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingLogActions._member_type_ (Runtime class dictionary)
- uilogging.player_satisfaction_rating.loggers - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingKeys - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingKeys._member_type_ (Runtime class dictionary)