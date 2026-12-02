# grinch.gui.Scaleform.daapi.view.battle.settings_window

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.Scaleform.daapi.view.battle.settings_window
- **Objects:** 87
- **Updated:** 2026-12-02 11:00:18

## Objects

### grinch.gui.Scaleform.daapi.view.battle.settings_window

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/settings_window.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "GrinchSettingsWindow", 
    "IBattleSessionProvider", 
    "R", 
    "SETTINGS_GROUP", 
    "SettingsTabIndex", 
    "SettingsWindow", 
    "absolute_import", 
    "backport", 
    "dependency"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.GrinchSettingsWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_GrinchSettingsWindow__sessionProvider", 
    "_TAB_NAME_TO_INDEX", 
    "_populate", 
    "as_setCountersDataS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.GrinchSettingsWindow._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.GrinchSettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.GrinchSettingsWindow.as_setCountersDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, countersData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.GrinchSettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider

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

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.R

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

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SETTINGS_GROUP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AIM_SETTINGS", 
    "CONTROLS_SETTINGS", 
    "FEEDBACK_SETTINGS", 
    "GAME_SETTINGS", 
    "GRAPHICS_SETTINGS", 
    "MARKERS_SETTINGS", 
    "SOUND_SETTINGS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsTabIndex

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AIM", 
    "CONTROL", 
    "FEEDBACK", 
    "GAME", 
    "GRAPHICS", 
    "MARKERS", 
    "SOUND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "_SettingsWindow__apply", 
    "_SettingsWindow__applyLimitedUISetting", 
    "_SettingsWindow__commitSettings", 
    "_SettingsWindow__getSettings", 
    "_SettingsWindow__getSettingsParam", 
    "_SettingsWindow__isGraphicsPresetApplied", 
    "_SettingsWindow__onServerSettingChanged", 
    "_SettingsWindow__onSettingsChanged", 
    "_SettingsWindow__refreshSettings", 
    "_SettingsWindow__restartGame", 
    "_SettingsWindow__setColorGradingTechnique", 
    "_SettingsWindow__setLimitedUISettingVisibility", 
    "_SettingsWindow__setPhysicsSoundVisibility", 
    "_SettingsWindow__updateInterfaceScale", 
    "_SettingsWindow__updateNewSettingsCounters", 
    "_applySettings", 
    "_dispose", 
    "_populate", 
    "_update", 
    "altBulbPreview", 
    "altVoicesPreview", 
    "anonymizerController", 
    "applySettings", 
    "artyBulbPreview", 
    "autodetectAcousticType", 
    "autodetectPhysicsSoundQuality", 
    "autodetectQuality", 
    "bwProto", 
    "canSelectAcousticType", 
    "canSelectPhysicsSoundQuality", 
    "isSoundModeValid", 
    "limitedUIController", 
    "lobbyContext", 
    "onCounterTargetVisited", 
    "onRecreateDevice", 
    "onSettingsChange", 
    "onTabSelected", 
    "onWindowClose", 
    "openColorSettings", 
    "openGammaWizard", 
    "restartNewbieBattleHints", 
    "settingsCore", 
    "showWarningDialog", 
    "startVOIPTest", 
    "stopAltBulbPreview", 
    "stopArtyBulbPreview", 
    "stopVoicesPreview", 
    "updateCaptureDevices"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SettingsWindowMeta.SettingsWindowMeta"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__apply

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__applyLimitedUISetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__commitSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__getSettingsParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__isGraphicsPresetApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__refreshSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__restartGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__setColorGradingTechnique

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__setLimitedUISettingVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__setPhysicsSoundVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__updateInterfaceScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__updateNewSettingsCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings, isCloseWnd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.altBulbPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sampleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.altVoicesPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings, isCloseWnd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.artyBulbPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sampleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.autodetectAcousticType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.autodetectPhysicsSoundQuality

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.autodetectQuality

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.canSelectAcousticType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.canSelectPhysicsSoundQuality

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.isSoundModeValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.onCounterTargetVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName, subTabName, controlsIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.onSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.onTabSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.openColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.openGammaWizard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.restartNewbieBattleHints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.showWarningDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dialogID, settings, isCloseWnd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.startVOIPTest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVoiceTestStarted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.stopAltBulbPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.stopArtyBulbPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.stopVoicesPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

### grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.updateCaptureDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow"
}

## Relationships

- grinch.gui.Scaleform.daapi.view.battle.settings_window.GrinchSettingsWindow - **INHERITS** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.GrinchSettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.GrinchSettingsWindow._populate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.GrinchSettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.GrinchSettingsWindow.as_setCountersDataS (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **INHERITS** -> gui.Scaleform.daapi.view.meta.SettingsWindowMeta.SettingsWindowMeta (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._update (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__applyLimitedUISetting (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__onServerSettingChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.showWarningDialog (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.altBulbPreview (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.autodetectAcousticType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._populate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.startVOIPTest (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__setPhysicsSoundVisibility (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.openGammaWizard (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__apply (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.stopArtyBulbPreview (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__setColorGradingTechnique (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.stopVoicesPreview (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__onSettingsChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.updateCaptureDevices (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.onWindowClose (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__getSettings (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.stopAltBulbPreview (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__commitSettings (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.onCounterTargetVisited (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.artyBulbPreview (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.canSelectAcousticType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._applySettings (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.isSoundModeValid (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.onSettingsChange (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__isGraphicsPresetApplied (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__updateNewSettingsCounters (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.altVoicesPreview (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__restartGame (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._dispose (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__getSettingsParam (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__refreshSettings (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.canSelectPhysicsSoundQuality (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__updateInterfaceScale (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.restartNewbieBattleHints (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.autodetectQuality (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.openColorSettings (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow._SettingsWindow__setLimitedUISettingVisibility (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.onTabSelected (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.autodetectPhysicsSoundQuality (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.onRecreateDevice (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsWindow.applySettings (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SETTINGS_GROUP - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.SettingsTabIndex - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.settings_window - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.settings_window - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.settings_window.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)