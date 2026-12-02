# gui.Scaleform.daapi.view.battle.shared.status_notifications.panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.status_notifications.panel
- **Objects:** 74
- **Updated:** 2026-12-02 11:00:53

## Objects

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "CROSSHAIR_VIEW_ID", 
    "IBattleSessionProvider", 
    "MethodsRules", 
    "StatusNotificationTimerPanel", 
    "StatusNotificationsPanelMeta", 
    "_COLORS", 
    "_logger", 
    "absolute_import", 
    "components", 
    "dependency", 
    "g_replayEvents", 
    "gui_event_dispatcher", 
    "isAutoReloadGun", 
    "logging", 
    "replay_components"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.CROSSHAIR_VIEW_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCADE", 
    "POSTMORTEM", 
    "SNIPER", 
    "STRATEGIC", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "clear", 
    "delay", 
    "delayable", 
    "isDelayerProcessed", 
    "isSkipable", 
    "processDelayer", 
    "skip", 
    "skipListenerNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.delay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName, notification, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.delayable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.isDelayerProcessed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.isSkipable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.processDelayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.skip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.skipListenerNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wrapper)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_DEFAULT_Y_SHIFT", 
    "_StatusNotificationTimerPanel__logDataCollection", 
    "_StatusNotificationTimerPanel__onCollectionUpdated", 
    "_StatusNotificationTimerPanel__onCrosshairViewChanged", 
    "_StatusNotificationTimerPanel__onReplayPaused", 
    "_StatusNotificationTimerPanel__onTimeWarpFinish", 
    "_StatusNotificationTimerPanel__setVerticalOffset", 
    "_VERTICAL_SHIFT_WITH_AUTOLOADER_IN_SNIPER_MODE", 
    "_addListeners", 
    "_addNotificationTimerSetting", 
    "_calcVerticalOffset", 
    "_dispose", 
    "_generateItems", 
    "_generateNotificationTimerSettings", 
    "_getComponentClass", 
    "_onVehicleControlling", 
    "_populate", 
    "_removeListeners", 
    "_sessionProvider", 
    "_updatePanelPosition"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.StatusNotificationsPanelMeta.StatusNotificationsPanelMeta", 
    "gui.shared.utils.MethodsRules.MethodsRules"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__logDataCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vOs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onCollectionUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vOs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onCrosshairViewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onReplayPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPaused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onTimeWarpFinish

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__setVerticalOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, verticalOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._addNotificationTimerSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._calcVerticalOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._generateItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._generateNotificationTimerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._getComponentClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._updatePanelPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "as_setDataS", 
    "as_setInitDataS", 
    "as_setSpeedS", 
    "as_setVerticalOffsetS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setSpeedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setVerticalOffsetS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offsetY)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel._COLORS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CUSTOM", 
    "GRAY", 
    "GREEN", 
    "GREEN_DISABLED", 
    "LIGHT_BLUE", 
    "ORANGE", 
    "ORANGE_WARNING", 
    "RED", 
    "WHITE", 
    "YELLOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel._logger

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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.g_replayEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_ReplayEvents__isLastWarpRewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onPlaybackSpeedChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isRecording", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpFinish", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPause", 
      "type": "Event.Event"
    }, 
    {
      "name": "onWatcherNotify", 
      "type": "Event.Event"
    }, 
    {
      "name": "onMuteSound", 
      "type": "Event.Event"
    }, 
    {
      "name": "onReplayTerminated", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ReplayEvents__isPlaying", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpStart", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReplayEvents._ReplayEvents"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.isAutoReloadGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel - **EXPOSES_RUNTIME_INSTANCE** -> ReplayEvents._ReplayEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel - **IMPORTS** -> gui.battle_control.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.components (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setVerticalOffsetS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setSpeedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.StatusNotificationsPanelMeta.StatusNotificationsPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel - **INHERITS** -> gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._addNotificationTimerSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._addListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._removeListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onCollectionUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__setVerticalOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onTimeWarpFinish (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._updatePanelPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__logDataCollection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._generateItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onReplayPaused (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._generateNotificationTimerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._calcVerticalOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._getComponentClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.delayable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.delay (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.isSkipable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.skip (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.skipListenerNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.processDelayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.isDelayerProcessed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel._COLORS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.CROSSHAIR_VIEW_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)