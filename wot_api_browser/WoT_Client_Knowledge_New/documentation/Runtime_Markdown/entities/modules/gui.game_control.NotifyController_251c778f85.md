# gui.game_control.NotifyController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.NotifyController
- **Objects:** 99
- **Updated:** 2026-12-02 11:05:08

## Objects

### gui.game_control.NotifyController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/NotifyController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "IBattleSessionProvider", 
    "INotifyController", 
    "ISettingsCore", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "NotifyController", 
    "POP_UP_CRITERIA", 
    "R", 
    "Settings", 
    "WindowLayer", 
    "_Settings", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "ap_decorators", 
    "backport", 
    "base64compat", 
    "dependency", 
    "event_dispatcher", 
    "events", 
    "g_eventBus", 
    "graphics", 
    "makeHtmlString", 
    "namedtuple", 
    "pickle"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.EVENT_BUS_SCOPE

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

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.game_control.NotifyController.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.game_control.NotifyController.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.game_control.NotifyController.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Events and Handlers

### gui.game_control.NotifyController.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.game_control.NotifyController.INotifyController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.game_control.NotifyController.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.game_control.NotifyController.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.NotifyController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CURRENT_LOW_FPS_WARNING_VERSION", 
    "LOW_FPS_VALUE", 
    "MIN_BATTLE_LENGHT", 
    "_NotifyController__clearCurrentFpsInfo", 
    "_NotifyController__closeSettingsWindow", 
    "_NotifyController__downgradePresetIndex", 
    "_NotifyController__getGraphicsPresetSetting", 
    "_NotifyController__getSettingsWindow", 
    "_NotifyController__handlePlayingTimeOnArena", 
    "_NotifyController__handleUiUpdated", 
    "_NotifyController__isNeedToShowPresetChangingDialog", 
    "_NotifyController__readSettings", 
    "_NotifyController__showI18nDialog", 
    "_NotifyController__updateLowFpsDialogVersion", 
    "_NotifyController__updatePresetSetting", 
    "_NotifyController__wrapHtmlMessage", 
    "_NotifyController__writeSettings", 
    "_startPlayingTimeListening", 
    "_startUIListening", 
    "_stopPlayingTimeListening", 
    "_stopUIListening", 
    "app", 
    "fini", 
    "init", 
    "sessionProvider", 
    "settingsCore", 
    "updateBattleFpsInfo"
  ], 
  "bases": [
    "skeletons.gui.game_control.INotifyController"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.NotifyController._NotifyController__clearCurrentFpsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.NotifyController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.NotifyController._NotifyController__closeSettingsWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.NotifyController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.game_control.NotifyController.NotifyController._NotifyController__downgradePresetIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.NotifyController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.NotifyController._NotifyController__getGraphicsPresetSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.NotifyController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Graphics and Rendering

### gui.game_control.NotifyController.NotifyController._NotifyController__getSettingsWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.NotifyController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.game_control.NotifyController.NotifyController._NotifyController__handlePlayingTimeOnArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.NotifyController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.NotifyController._NotifyController__handleUiUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.NotifyController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.NotifyController._NotifyController__isNeedToShowPresetChangingDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.NotifyController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.game_control.NotifyController.NotifyController._NotifyController__readSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.NotifyController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController.NotifyController._NotifyController__showI18nDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.NotifyController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.game_control.NotifyController.NotifyController._NotifyController__updateLowFpsDialogVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.NotifyController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.game_control.NotifyController.NotifyController._NotifyController__updatePresetSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.NotifyController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.NotifyController._NotifyController__wrapHtmlMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.NotifyController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.NotifyController._NotifyController__writeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.NotifyController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController.NotifyController._startPlayingTimeListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.NotifyController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.NotifyController._startUIListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.NotifyController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.NotifyController._stopPlayingTimeListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.NotifyController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.NotifyController._stopUIListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.NotifyController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.NotifyController.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.NotifyController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.NotifyController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.NotifyController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.NotifyController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.NotifyController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.NotifyController.updateBattleFpsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avgBattleFps, battlePlayingTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController.NotifyController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.POP_UP_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.game_control.NotifyController._Settings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_Settings(presetChangingVersion, lastBattleAvgFps)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "lastBattleAvgFps", 
    "presetChangingVersion"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController._Settings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController._Settings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController._Settings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _Settings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController._Settings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController._Settings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _Settings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.NotifyController._Settings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController._Settings.lastBattleAvgFps

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController._Settings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController._Settings.presetChangingVersion

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController._Settings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.NotifyController.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.NotifyController.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.NotifyController.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.game_control.NotifyController - **IMPORTS** -> Settings (Runtime module namespace reference)
- gui.game_control.NotifyController - **IMPORTS** -> gui.app_loader.decorators (Runtime module namespace reference)
- gui.game_control.NotifyController - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.game_control.NotifyController - **IMPORTS** -> gui.shared.utils.graphics (Runtime module namespace reference)
- gui.game_control.NotifyController - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.game_control.NotifyController.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.NotifyController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.NotifyController.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.NotifyController.ISettingsCore.isReady (Runtime property descriptor)
- gui.game_control.NotifyController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.NotifyController.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.NotifyController.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.NotifyController.ISettingsCore.applySetting (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.NotifyController.ISettingsCore.fini (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.NotifyController.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.NotifyController.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.game_control.NotifyController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.NotifyController.ISettingsCore.packSettings (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.NotifyController.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.NotifyController.ISettingsCore.clear (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.NotifyController.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.game_control.NotifyController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.NotifyController.ISettingsCore.init (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.NotifyController.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.NotifyController.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.NotifyController.ISettingsCore.getSetting (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.NotifyController.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.NotifyController.ISettingsCore.storages (Runtime property descriptor)
- gui.game_control.NotifyController.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.NotifyController.ISettingsCore.options (Runtime property descriptor)
- gui.game_control.NotifyController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.NotifyController.ISettingsCore.applySettings (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.NotifyController.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.game_control.NotifyController.INotifyController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.NotifyController._Settings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.NotifyController._Settings - **DECLARES_METHOD** -> gui.game_control.NotifyController._Settings._make (Runtime class dictionary)
- gui.game_control.NotifyController._Settings - **DECLARES_METHOD** -> gui.game_control.NotifyController._Settings._replace (Runtime class dictionary)
- gui.game_control.NotifyController._Settings - **DECLARES_PROPERTY** -> gui.game_control.NotifyController._Settings.lastBattleAvgFps (Runtime property descriptor)
- gui.game_control.NotifyController._Settings - **DECLARES_METHOD** -> gui.game_control.NotifyController._Settings._asdict (Runtime class dictionary)
- gui.game_control.NotifyController._Settings - **DECLARES_PROPERTY** -> gui.game_control.NotifyController._Settings.presetChangingVersion (Runtime property descriptor)
- gui.game_control.NotifyController - **IMPORTS** -> py2to3.compat.base64compat (Runtime module namespace reference)
- gui.game_control.NotifyController.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.NotifyController.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.NotifyController - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.NotifyController - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.NotifyController.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.NotifyController.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.NotifyController.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.NotifyController.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.NotifyController.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.start (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.NotifyController.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.NotifyController.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.NotifyController.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.NotifyController.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.game_control.NotifyController - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)
- gui.game_control.NotifyController - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.game_control.NotifyController.NotifyController - **INHERITS** -> skeletons.gui.game_control.INotifyController (Runtime class __bases__)
- gui.game_control.NotifyController.NotifyController - **DECLARES_METHOD** -> gui.game_control.NotifyController.NotifyController._NotifyController__handleUiUpdated (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController - **DECLARES_METHOD** -> gui.game_control.NotifyController.NotifyController._NotifyController__isNeedToShowPresetChangingDialog (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController - **DECLARES_METHOD** -> gui.game_control.NotifyController.NotifyController._NotifyController__handlePlayingTimeOnArena (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController - **DECLARES_PROPERTY** -> gui.game_control.NotifyController.NotifyController.app (Runtime property descriptor)
- gui.game_control.NotifyController.NotifyController - **DECLARES_METHOD** -> gui.game_control.NotifyController.NotifyController._NotifyController__getGraphicsPresetSetting (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController - **DECLARES_METHOD** -> gui.game_control.NotifyController.NotifyController._NotifyController__wrapHtmlMessage (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController - **DECLARES_METHOD** -> gui.game_control.NotifyController.NotifyController.fini (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController - **DECLARES_METHOD** -> gui.game_control.NotifyController.NotifyController._NotifyController__readSettings (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController - **DECLARES_METHOD** -> gui.game_control.NotifyController.NotifyController._NotifyController__clearCurrentFpsInfo (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController - **DECLARES_METHOD** -> gui.game_control.NotifyController.NotifyController._NotifyController__closeSettingsWindow (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController - **DECLARES_METHOD** -> gui.game_control.NotifyController.NotifyController._NotifyController__downgradePresetIndex (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController - **DECLARES_METHOD** -> gui.game_control.NotifyController.NotifyController._stopUIListening (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController - **DECLARES_METHOD** -> gui.game_control.NotifyController.NotifyController._NotifyController__updatePresetSetting (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController - **DECLARES_METHOD** -> gui.game_control.NotifyController.NotifyController._startUIListening (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController - **DECLARES_METHOD** -> gui.game_control.NotifyController.NotifyController._startPlayingTimeListening (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController - **DECLARES_METHOD** -> gui.game_control.NotifyController.NotifyController._NotifyController__getSettingsWindow (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController - **DECLARES_METHOD** -> gui.game_control.NotifyController.NotifyController._NotifyController__updateLowFpsDialogVersion (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController - **DECLARES_METHOD** -> gui.game_control.NotifyController.NotifyController._NotifyController__showI18nDialog (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController - **DECLARES_METHOD** -> gui.game_control.NotifyController.NotifyController._stopPlayingTimeListening (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController - **DECLARES_METHOD** -> gui.game_control.NotifyController.NotifyController.init (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController - **DECLARES_METHOD** -> gui.game_control.NotifyController.NotifyController._NotifyController__writeSettings (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController - **DECLARES_METHOD** -> gui.game_control.NotifyController.NotifyController.updateBattleFpsInfo (Runtime class dictionary)