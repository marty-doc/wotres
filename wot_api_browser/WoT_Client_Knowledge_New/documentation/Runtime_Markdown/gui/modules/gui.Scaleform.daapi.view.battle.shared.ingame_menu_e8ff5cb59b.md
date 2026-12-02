# gui.Scaleform.daapi.view.battle.shared.ingame_menu

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.ingame_menu
- **Objects:** 202
- **Updated:** 2026-12-02 11:00:47

## Objects

### gui.Scaleform.daapi.view.battle.shared.ingame_menu

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/ingame_menu.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "BattleExitResult", 
    "BattleGUIKeyHandler", 
    "BattleReplay", 
    "DIALOG_BUTTON_ID", 
    "DialogsInterface", 
    "GLOBAL_VARS_MGR_CONSTS", 
    "GUI_SETTINGS", 
    "I18nConfirmDialogMeta", 
    "IBattleSessionProvider", 
    "IConnectionManager", 
    "INGAMEMENU_CONSTANTS", 
    "INTERFACE_STATES", 
    "IServerStatsController", 
    "IngameMenu", 
    "IngameMenuMeta", 
    "MENU", 
    "TOOLTIPS", 
    "VIEW_ALIAS", 
    "absolute_import", 
    "adisp_process", 
    "battle_event_dispatcher", 
    "constants", 
    "dependency", 
    "events", 
    "getCountNewSettings", 
    "i18n", 
    "makeHtmlString", 
    "makeTooltip", 
    "shared_event_dispatcher", 
    "showExitWindow", 
    "showLeaverAliveWindow", 
    "showLeaverReplayWindow", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleExitResult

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

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleExitResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleExitResult"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleExitResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BattleExitResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleExitResult"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleExitResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BattleExitResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleExitResult"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleExitResult.isDeserter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleExitResult"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleExitResult.playerInfo

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleExitResult"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleGUIKeyHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "handleEscKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleGUIKeyHandler.handleEscKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleGUIKeyHandler"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.DIALOG_BUTTON_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CLOSE", 
    "HYPERLINK", 
    "SUBMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.GLOBAL_VARS_MGR_CONSTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BATTLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.I18nConfirmDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager"
}

**Additional Topics:** Client-Server Communication

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.INGAMEMENU_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CANCEL", 
    "HELP", 
    "QUIT", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.INTERFACE_STATES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "HIDE_ALL_SERVER_INFO", 
    "HIDE_SERVER_STATS", 
    "SHOW_ALL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IServerStatsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFormattedStats", 
    "getStats", 
    "onStatsReceived"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IServerStatsController.getFormattedStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IServerStatsController"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IServerStatsController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IServerStatsController"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu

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

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._IngameMenu__doLeaveTutorial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._IngameMenu__isPlayerIGR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._IngameMenu__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._IngameMenu__updateNewSettingsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._doExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._doLeaveArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._setMenuButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._setMenuButtonsLabels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._setServerStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._showLeaverAliveWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isPlayerIGR)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.cancelClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.handleEscKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.helpClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.onCounterNeedUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.quitBattleClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.settingsClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "as_removeCounterS", 
    "as_setCounterS", 
    "as_setMenuButtonsLabelsS", 
    "as_setMenuButtonsS", 
    "as_setServerSettingS", 
    "as_setServerStatsS", 
    "as_setVisibilityS", 
    "cancelClick", 
    "helpClick", 
    "onCounterNeedUpdate", 
    "quitBattleClick", 
    "settingsClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.as_removeCounterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, counters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.as_setCounterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, counters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.as_setMenuButtonsLabelsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, helpLabel, settingsLabel, cancelLabel, quitLabel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.as_setMenuButtonsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttons)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.as_setServerSettingS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverName, tooltipFullData, serverState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.as_setServerStatsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats, tooltipType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.as_setVisibilityS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.cancelClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.helpClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.onCounterNeedUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.quitBattleClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.settingsClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU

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

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS"
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.getCountNewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.showExitWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.showLeaverAliveWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.showLeaverReplayWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ingame_menu.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.INGAMEMENU_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu - **INHERITS** -> gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu - **INHERITS** -> gui.Scaleform.managers.battle_input.BattleGUIKeyHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.cancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._showLeaverAliveWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.quitBattleClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.helpClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.onCounterNeedUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.settingsClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._doLeaveArena (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._setMenuButtons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.handleEscKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._setMenuButtonsLabels (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._IngameMenu__updateNewSettingsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._IngameMenu__doLeaveTutorial (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._IngameMenu__isPlayerIGR (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._doExit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._setServerStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenu._IngameMenu__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.I18nConfirmDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleExitResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleExitResult - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleExitResult._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleExitResult - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleExitResult.playerInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleExitResult - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleExitResult._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleExitResult - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleExitResult._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleExitResult - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleExitResult.isDeserter (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.DIALOG_BUTTON_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.GLOBAL_VARS_MGR_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleGUIKeyHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleGUIKeyHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.BattleGUIKeyHandler.handleEscKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.isConnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.areaID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.loginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.disconnect (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.databaseID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.as_setMenuButtonsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.as_removeCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.quitBattleClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.cancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.onCounterNeedUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.helpClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.as_setVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.as_setCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.as_setServerSettingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.settingsClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.as_setServerStatsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IngameMenuMeta.as_setMenuButtonsLabelsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IServerStatsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IServerStatsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IServerStatsController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.IServerStatsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ingame_menu.IServerStatsController.getFormattedStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu.INTERFACE_STATES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ingame_menu - **IMPORTS** -> gui.battle_control.event_dispatcher (Runtime module namespace reference)