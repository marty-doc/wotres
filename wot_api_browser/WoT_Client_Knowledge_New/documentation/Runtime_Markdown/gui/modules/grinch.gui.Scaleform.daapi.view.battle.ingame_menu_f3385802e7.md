# grinch.gui.Scaleform.daapi.view.battle.ingame_menu

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.Scaleform.daapi.view.battle.ingame_menu
- **Objects:** 83
- **Updated:** 2026-12-02 11:00:16

## Objects

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ingame_menu.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "AsyncReturn", 
    "BattleExitResult", 
    "DialogButtons", 
    "EVENT_BUS_SCOPE", 
    "GrinchIngameMenu", 
    "IBattleSessionProvider", 
    "IngameMenu", 
    "LoadViewEvent", 
    "R", 
    "SFViewLoadParams", 
    "VIEW_ALIAS", 
    "_DIMMER_ALPHA", 
    "_PREMATURE_LEAVE_DIALOG_ID", 
    "_showLeaverAliveWindow", 
    "absolute_import", 
    "dependency", 
    "g_eventBus", 
    "wg_async", 
    "wg_await"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BattleExitResult(isDeserter, playerInfo)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isDeserter", 
    "playerInfo"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BattleExitResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BattleExitResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult.isDeserter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult.playerInfo

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.DialogButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.EVENT_BUS_SCOPE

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

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getExitResult", 
    "_showLeaverAliveWindow", 
    "sessionProvider", 
    "settingsClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu._getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu._showLeaverAliveWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerIGR)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu.settingsClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider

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

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_IngameMenu__doLeaveTutorial", 
    "_IngameMenu__isPlayerIGR", 
    "_IngameMenu__onViewLoaded", 
    "_IngameMenu__updateNewSettingsCount", 
    "_dispose", 
    "_doExit", 
    "_doLeaveArena", 
    "_getExitResult", 
    "_populate", 
    "_setMenuButtons", 
    "_setMenuButtonsLabels", 
    "_setServerSettings", 
    "_setServerStats", 
    "_showLeaverAliveWindow", 
    "cancelClick", 
    "connectionMgr", 
    "handleEscKey", 
    "helpClick", 
    "onCounterNeedUpdate", 
    "onWindowClose", 
    "quitBattleClick", 
    "serverStats", 
    "sessionProvider", 
    "settingsClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta", 
    "gui.Scaleform.managers.battle_input.BattleGUIKeyHandler"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._IngameMenu__doLeaveTutorial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._IngameMenu__isPlayerIGR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._IngameMenu__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._IngameMenu__updateNewSettingsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._doExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._doLeaveArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._setMenuButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._setMenuButtonsLabels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._setServerStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._showLeaverAliveWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isPlayerIGR)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.cancelClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.handleEscKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.helpClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.onCounterNeedUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.quitBattleClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.settingsClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.LoadViewEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.R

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

**Additional Topics:** XML and Game Configuration

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.SFViewLoadParams"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.VIEW_ALIAS._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ingame_menu.VIEW_ALIAS"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu._DIMMER_ALPHA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu._PREMATURE_LEAVE_DIALOG_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

PREMATURE_LEAVE_DIALOG

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu._showLeaverAliveWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.gui.Scaleform.daapi.view.battle.ingame_menu.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu - **INHERITS** -> gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu - **INHERITS** -> gui.Scaleform.managers.battle_input.BattleGUIKeyHandler (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.cancelClick (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._showLeaverAliveWindow (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._getExitResult (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.quitBattleClick (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.helpClick (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.onCounterNeedUpdate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.settingsClick (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._dispose (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._doLeaveArena (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._setMenuButtons (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.handleEscKey (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._setMenuButtonsLabels (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._populate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._setServerSettings (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._IngameMenu__updateNewSettingsCount (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._IngameMenu__doLeaveTutorial (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu.onWindowClose (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._IngameMenu__isPlayerIGR (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._doExit (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._setServerStats (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IngameMenu._IngameMenu__onViewLoaded (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult._make (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult.playerInfo (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult._replace (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult._asdict (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.BattleExitResult.isDeserter (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.LoadViewEvent - **INHERITS** -> gui.shared.events._ViewEvent (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu.settingsClick (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu._showLeaverAliveWindow (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.GrinchIngameMenu._getExitResult (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.VIEW_ALIAS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.VIEW_ALIAS - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.VIEW_ALIAS._const_type (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ingame_menu.SFViewLoadParams - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.ingame_menu.SFViewLoadParams.uiImpl (Runtime property descriptor)