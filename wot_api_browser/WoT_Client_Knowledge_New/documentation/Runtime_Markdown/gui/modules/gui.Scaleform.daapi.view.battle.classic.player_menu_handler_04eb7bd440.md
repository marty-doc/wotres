# gui.Scaleform.daapi.view.battle.classic.player_menu_handler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.classic.player_menu_handler
- **Objects:** 193
- **Updated:** 2026-12-02 11:00:42

## Objects

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/classic/player_menu_handler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "AbstractContextMenuHandler", 
    "BATTLE_CHAT_OPTION_ID", 
    "BattleDenunciator", 
    "COMMENDATIONS_OPTION_ID", 
    "CommendationHelpers", 
    "CommendationsSource", 
    "CommendationsState", 
    "DENUNCIATIONS", 
    "DENUNCIATIONS_MAP", 
    "DENUNCIATIONS_PER_DAY", 
    "DYN_SQUAD_OPTION_ID", 
    "EVENT_BUS_SCOPE", 
    "IBattleSessionProvider", 
    "ICommendationsController", 
    "IS_CHINA", 
    "InBattleContextMenuLogger", 
    "MENU", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "PlayerContextMenuInfo", 
    "PlayerMenuHandler", 
    "PlayerSatisfactionRatingCMActions", 
    "USER", 
    "UserEntityScope", 
    "UsersStorage", 
    "_BOT_NO_ACTIONS_OPTION_ID", 
    "_D_STATUS", 
    "_OPTIONS_HANDLERS", 
    "_OPTION_ICONS", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "i18n", 
    "logging", 
    "proto_getter"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_AbstractContextMenuHandler__makeOptDataDefaults", 
    "_clearFlashValues", 
    "_dispatchChanges", 
    "_generateOptions", 
    "_initFlashValues", 
    "_makeItem", 
    "_makeSeparator", 
    "app", 
    "cmProxy", 
    "fini", 
    "getCMInfo", 
    "getOptions", 
    "makeItem", 
    "onOptionSelect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler._AbstractContextMenuHandler__makeOptDataDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (optInitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler._clearFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler._dispatchChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler._makeItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler._makeSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler.cmProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler.getCMInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler.getOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler.makeItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler.onOptionSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.BATTLE_CHAT_OPTION_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "DISABLE_COMMUNICATIONS", 
    "ENABLE_COMMUNICATIONS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.BattleDenunciator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getViolatorKind", 
    "_makeNotification", 
    "getArenaUniqueID", 
    "getDenunciationsLeft", 
    "sessionProvider"
  ], 
  "bases": [
    "gui.shared.denunciator.Denunciator"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.BattleDenunciator._getViolatorKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, violatorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.BattleDenunciator"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.BattleDenunciator._makeNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.BattleDenunciator"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.BattleDenunciator.getArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.BattleDenunciator"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.BattleDenunciator.getDenunciationsLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.BattleDenunciator"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.COMMENDATIONS_OPTION_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "COMMEND_BACK", 
    "COMMEND_FIRST", 
    "MUTUAL_COMMENDATION", 
    "OUTGOING_COMMENDATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsSource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CALLOUT", 
    "EARS", 
    "TAB_SCREEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "MUTUAL", 
    "RECEIVED", 
    "SENT", 
    "UNSENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_transitionStateOnReceive", 
    "_transitionStateOnSend", 
    "_value2member_map_", 
    "canSend", 
    "isReceived", 
    "isSent", 
    "transition"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState._transitionStateOnReceive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState._transitionStateOnSend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState.canSend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState.isReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState.isSent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState.transition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSender)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.DENUNCIATIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "APPEAL", 
    "BOT", 
    "ENEMY_ORDER", 
    "FORBIDDEN_NICK", 
    "INCORRECT_BEHAVIOR", 
    "NOT_FAIR_PLAY", 
    "ORDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.DENUNCIATIONS_PER_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.DYN_SQUAD_OPTION_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_INVITATION", 
    "IN_SQUAD", 
    "REJECT_INVITATION", 
    "SENT_INVITATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.EVENT_BUS_SCOPE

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

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.ICommendationsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isCommendationsEnabled", 
    "isLiveTagsEnabled", 
    "onSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.ICommendationsController.isCommendationsEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.ICommendationsController"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.ICommendationsController.isLiveTagsEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.ICommendationsController"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IS_CHINA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.InBattleContextMenuLogger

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

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.InBattleContextMenuLogger.onViewFinalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.InBattleContextMenuLogger"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.InBattleContextMenuLogger.setContextMenuAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.InBattleContextMenuLogger"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER_BONUS_BOOSTER_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_FL_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_XP", 
    "BOOSTER_BONUS_ENUM", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_ENUM", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_REPAIR", 
    "BOOSTER_DESCRIPTION_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_EFFECTTIME", 
    "BOOSTER_DESCRIPTION_EFFECTVALUETIME", 
    "BOOSTER_DESCRIPTION_ENUM", 
    "BOOSTER_INFLUENCE_BOOSTER_CREDITS", 
    "BOOSTER_INFLUENCE_BOOSTER_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FL_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_XP", 
    "BOOSTER_INFLUENCE_ENUM", 
    "BOOSTER_LABEL_BOOSTER_CREDITS", 
    "BOOSTER_LABEL_BOOSTER_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_XP", 
    "BOOSTER_LIMIT_BOOSTER_FL_XP", 
    "BOOSTER_LIMIT_ENUM", 
    "BOOSTER_QUALITY_BIG", 
    "BOOSTER_QUALITY_ENUM", 
    "BOOSTER_QUALITY_MEDIUM", 
    "BOOSTER_QUALITY_SMALL", 
    "BOOSTER_USERNAME_BOOSTER_CREDITS", 
    "BOOSTER_USERNAME_BOOSTER_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_FL_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_REPAIR", 
    "BOOSTER_USERNAME_BOOSTER_XP", 
    "BOOSTER_USERNAME_ENUM", 
    "BROWSER_CUSTOMTITLE_ENUM", 
    "BROWSER_CUSTOMTITLE_FORT_CONGRATULATION", 
    "BROWSER_CUSTOMTITLE_FORT_OFFENSIVERESULT", 
    "BROWSER_DATAUNAVAILABLE_DESCRIPTION", 
    "BROWSER_DATAUNAVAILABLE_HEADER", 
    "BROWSER_WINDOW_TITLE", 
    "CAROUSELFILTER_IGR", 
    "CAROUSEL_TANK_FILTER_ALL", 
    "CAROUSEL_TANK_FILTER_ASSAULT", 
    "CAROUSEL_TANK_FILTER_AT_SPG", 
    "CAROUSEL_TANK_FILTER_BREAK", 
    "CAROUSEL_TANK_FILTER_CANINSTALLATTACHMENTS", 
    "CAROUSEL_TANK_FILTER_HEAVYTANK", 
    "CAROUSEL_TANK_FILTER_LIGHTTANK", 
    "CAROUSEL_TANK_FILTER_MEDIUMTANK", 
    "CAROUSEL_TANK_FILTER_OWN3DSTYLE", 
    "CAROUSEL_TANK_FILTER_READY", 
    "CAROUSEL_TANK_FILTER_SCOUT", 
    "CAROUSEL_TANK_FILTER_SNIPER", 
    "CAROUSEL_TANK_FILTER_SPG", 
    "CAROUSEL_TANK_FILTER_SUPPORT", 
    "CAROUSEL_TANK_FILTER_UNIVERSAL", 
    "CENTERISAVAILABLE", 
    "CENTERISUNAVAILABLE", 
    "CLASSES_ANYTYPE", 
    "CLASSES_AT_SPG", 
    "CLASSES_HEAVYTANK", 
    "CLASSES_LIGHTTANK", 
    "CLASSES_MEDIUMTANK", 
    "CLASSES_SHORT_ALLIANCE_FRANCE", 
    "CLASSES_SHORT_ALLIANCE_GERMANY", 
    "CLASSES_SHORT_ALLIANCE_USA", 
    "CLASSES_SHORT_ALLIANCE_USSR", 
    "CLASSES_SHORT_AT_SPG", 
    "CLASSES_SHORT_ENUM", 
    "CLASSES_SHORT_HEAVYTANK", 
    "CLASSES_SHORT_LIGHTTANK", 
    "CLASSES_SHORT_MEDIUMTANK", 
    "CLASSES_SHORT_SPG", 
    "CLASSES_SPG", 
    "COMMON_PREMIUMBUY", 
    "COMMON_PREMIUMCONTINUE", 
    "CONTEXTMENU_ACCEPTINVITATIONTOSQUAD", 
    "CONTEXTMENU_ADDTOFRIENDS", 
    "CONTEXTMENU_ADDTOIGNORED", 
    "CONTEXTMENU_APPEAL", 
    "CONTEXTMENU_ASSIGNOFFICER", 
    "CONTEXTMENU_ASSIGNPRIVATE", 
    "CONTEXTMENU_BOT", 
    "CONTEXTMENU_BOTNOACTIONS", 
    "CONTEXTMENU_BUY", 
    "CONTEXTMENU_BUYANDEQUIP", 
    "CONTEXTMENU_BUYORTRADEIN", 
    "CONTEXTMENU_CANCELBUY", 
    "CONTEXTMENU_CLANINFO", 
    "CONTEXTMENU_COMMENDBACK", 
    "CONTEXTMENU_COMMENDFIRST", 
    "CONTEXTMENU_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MessengerStorageDescriptor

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

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MessengerStorageDescriptor"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PROTO_TYPE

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

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerContextMenuInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "avatarSessionID", 
    "battleUser", 
    "isAlly", 
    "isBot", 
    "isFriend", 
    "isIgnored", 
    "isMuted", 
    "isTemporaryIgnored", 
    "sessionProvider", 
    "userName", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "_PlayerMenuHandler__addBotInfo", 
    "_PlayerMenuHandler__addCommendationInfo", 
    "_PlayerMenuHandler__addCommunicationInfo", 
    "_PlayerMenuHandler__addDenunciationsInfo", 
    "_PlayerMenuHandler__addDynSquadInfo", 
    "_PlayerMenuHandler__addFriendshipInfo", 
    "_PlayerMenuHandler__addIgnoreInfo", 
    "_PlayerMenuHandler__addMutedInfo", 
    "_PlayerMenuHandler__handleHideCursor", 
    "_PlayerMenuHandler__isAppealsForTopicEnabled", 
    "_clearFlashValues", 
    "_generateOptions", 
    "_getOptionIcon", 
    "_getOptionInitData", 
    "_initFlashValues", 
    "acceptInvitation", 
    "addFriend", 
    "appealBot", 
    "appealForbiddenNick", 
    "appealIncorrectBehavior", 
    "appealNotFairPlay", 
    "arenaVisitor", 
    "bwProto", 
    "commend", 
    "commendationsCtrl", 
    "disableCommunications", 
    "enableCommunications", 
    "fini", 
    "rejectInvitation", 
    "removeFriend", 
    "sendInvitation", 
    "sessionProvider", 
    "setIgnored", 
    "setMuted", 
    "unsetIgnored", 
    "unsetMuted"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._PlayerMenuHandler__addBotInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._PlayerMenuHandler__addCommendationInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._PlayerMenuHandler__addCommunicationInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._PlayerMenuHandler__addDenunciationsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._PlayerMenuHandler__addDynSquadInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._PlayerMenuHandler__addFriendshipInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._PlayerMenuHandler__addIgnoreInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._PlayerMenuHandler__addMutedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._PlayerMenuHandler__handleHideCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._PlayerMenuHandler__isAppealsForTopicEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, topic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._clearFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._getOptionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, optionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._getOptionInitData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.acceptInvitation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.addFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.appealBot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.appealForbiddenNick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.appealIncorrectBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.appealNotFairPlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.commend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.disableCommunications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.enableCommunications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.rejectInvitation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.removeFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.sendInvitation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.setIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.setMuted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.unsetIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.unsetMuted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerSatisfactionRatingCMActions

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

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerSatisfactionRatingCMActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerSatisfactionRatingCMActions"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.USER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ADD_TO_FRIENDS", 
    "ADD_TO_IGNORED", 
    "CLAN_INFO", 
    "COPY_TO_CLIPBOARD", 
    "CREATE_BATTLE_ROYALE_SQUAD", 
    "CREATE_EVENT_SQUAD", 
    "CREATE_MAPBOX_SQUAD", 
    "CREATE_PRIVATE_CHANNEL", 
    "CREATE_SQUAD", 
    "END_REFERRAL_COMPANY", 
    "INFO", 
    "INVITE", 
    "REMOVE_FROM_FRIENDS", 
    "REMOVE_FROM_IGNORED", 
    "REQUEST_FRIENDSHIP", 
    "SEND_CLAN_INVITE", 
    "SET_MUTED", 
    "UNSET_MUTED", 
    "VEHICLE_INFO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UserEntityScope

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

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage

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

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler._BOT_NO_ACTIONS_OPTION_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

botNoActions

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler._D_STATUS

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

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.proto_getter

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

### gui.Scaleform.daapi.view.battle.classic.player_menu_handler.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.player_menu_handler.proto_getter"
}

## Relationships

- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.DYN_SQUAD_OPTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.InBattleContextMenuLogger - **INHERITS** -> uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.InBattleContextMenuLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.InBattleContextMenuLogger.onViewFinalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.InBattleContextMenuLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.InBattleContextMenuLogger.setContextMenuAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.BattleDenunciator - **INHERITS** -> gui.shared.denunciator.Denunciator (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.BattleDenunciator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.BattleDenunciator._getViolatorKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.BattleDenunciator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.BattleDenunciator._makeNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.BattleDenunciator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.BattleDenunciator.getDenunciationsLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.BattleDenunciator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.BattleDenunciator.getArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerSatisfactionRatingCMActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerSatisfactionRatingCMActions - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerSatisfactionRatingCMActions._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.USER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.COMMENDATIONS_OPTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **INHERITS** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._clearFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.setMuted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.unsetIgnored (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._PlayerMenuHandler__addIgnoreInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.rejectInvitation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.commend (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.sendInvitation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._getOptionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.unsetMuted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.enableCommunications (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._PlayerMenuHandler__addMutedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._getOptionInitData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._PlayerMenuHandler__addFriendshipInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._PlayerMenuHandler__addCommendationInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.appealForbiddenNick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.disableCommunications (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._PlayerMenuHandler__addDynSquadInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.appealNotFairPlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.acceptInvitation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._PlayerMenuHandler__addBotInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._PlayerMenuHandler__handleHideCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.appealIncorrectBehavior (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.removeFriend (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.addFriend (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._PlayerMenuHandler__isAppealsForTopicEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.setIgnored (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler.appealBot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._PlayerMenuHandler__addCommunicationInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerMenuHandler._PlayerMenuHandler__addDenunciationsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState.canSend (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState.isReceived (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState.isSent (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState._transitionStateOnSend (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState.transition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsState._transitionStateOnReceive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.ICommendationsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.ICommendationsController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.ICommendationsController.isLiveTagsEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.ICommendationsController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.ICommendationsController.isCommendationsEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.DENUNCIATIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MessengerStorageDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UserEntityScope - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler._clearFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler.app (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler.onOptionSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler.makeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler._AbstractContextMenuHandler__makeOptDataDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler._makeSeparator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler.getOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler._dispatchChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler.getCMInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler.cmProxy (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler._makeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.AbstractContextMenuHandler._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler - **IMPORTS** -> commendations_common.CommendationHelpers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.getEmptyGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.reduce (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.getGroupsDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.getUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.removeUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.isGroupEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.getCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage._getServerRevKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.removeTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.markAsBreaker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.getOpenedGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.setOpenedGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.setUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.setClanMembersList (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.clearBreakers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.isClanMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.getUserGuiType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage._getCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage._setCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.addUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.getList (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.switch (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.isGroupExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.UsersStorage.addEmptyGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.CommendationsSource - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.PlayerContextMenuInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.BATTLE_CHAT_OPTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler._D_STATUS - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.player_menu_handler.proto_getter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.player_menu_handler.proto_getter.get (Runtime class dictionary)