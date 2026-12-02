# last_stand.gui.scaleform.daapi.view.battle.voip_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.voip_helper
- **Objects:** 84
- **Updated:** 2026-12-02 11:21:25

## Objects

### last_stand.gui.scaleform.daapi.view.battle.voip_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "CommandMapping", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "InputHandler", 
    "Keys", 
    "LSVoipHelper", 
    "R", 
    "SOUND", 
    "SoundGroups", 
    "VOIP", 
    "_KEY_NONE_TEXT", 
    "_VOICE_CHAT_ENTER_SOUND_EVENT", 
    "_VOICE_CHAT_EXIT_SOUND_EVENT", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_keyEventHandlers", 
    "getKey", 
    "getReadableKey", 
    "typing", 
    "weakref"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.BATTLE_CTRL_ID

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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider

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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore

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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_LSVoipHelper__component", 
    "_LSVoipHelper__getKeyBind", 
    "_LSVoipHelper__handleKeyDown", 
    "_LSVoipHelper__handleKeyUp", 
    "_LSVoipHelper__handleVoipStatusKeyEvent", 
    "_LSVoipHelper__isAvailable", 
    "_LSVoipHelper__sessionProvider", 
    "_LSVoipHelper__settingsCore", 
    "_LSVoipHelper__subscribe", 
    "_LSVoipHelper__unsubscribe", 
    "_LSVoipHelper__update", 
    "_onSettingsChanged", 
    "_playsound", 
    "_updateMapping", 
    "_voipController", 
    "dispose", 
    "isEnabled", 
    "isJoined", 
    "populate", 
    "toggleChannelConnection", 
    "toggleMute"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__getKeyBind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__handleKeyDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__handleKeyUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__handleVoipStatusKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._playsound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._updateMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._voipController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.isJoined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.toggleChannelConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.toggleMute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isMuted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.R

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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.SOUND

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "ALT_VOICES", 
    "AMBIENT", 
    "ARTY_SHOT_ALERT_SOUND", 
    "BASS_BOOST", 
    "CAPTURE_DEVICES", 
    "DETECTION_ALERT_SOUND", 
    "EFFECTS", 
    "GAME_EVENT_AMBIENT", 
    "GAME_EVENT_EFFECTS", 
    "GAME_EVENT_GUI", 
    "GAME_EVENT_MUSIC", 
    "GAME_EVENT_VEHICLES", 
    "GAME_EVENT_VOICE", 
    "GUI", 
    "LOW_QUALITY", 
    "MASTER", 
    "MASTER_TOGGLE", 
    "MUSIC", 
    "MUSIC_HANGAR", 
    "NATIONS_VOICES", 
    "NIGHT_MODE", 
    "PHYSICS_QUALITY", 
    "SOUND_DEVICE", 
    "SOUND_QUALITY", 
    "SOUND_QUALITY_VISIBLE", 
    "SOUND_SPEAKERS", 
    "SUBTITLES", 
    "VEHICLES", 
    "VOICE_NOTIFICATION", 
    "VOIP_ENABLE", 
    "VOIP_ENABLE_CHANNEL", 
    "VOIP_MASTER", 
    "VOIP_MASTER_FADE", 
    "VOIP_MIC", 
    "VOIP_SUPPORTED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper._VOICE_CHAT_ENTER_SOUND_EVENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_voicechat_enter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio

### last_stand.gui.scaleform.daapi.view.battle.voip_helper._VOICE_CHAT_EXIT_SOUND_EVENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_voicechat_exit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.getKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.getReadableKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.voip_helper.SOUND - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper - **IMPORTS** -> gui.InputHandler (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.clearStorages (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.isReady (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.revertSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.applySetting (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.fini (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.applyStorages (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.interfaceScale (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.packSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.isSettingChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.clear (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.serverSettings (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.init (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.previewSetting (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.getSetting (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.getApplyMethod (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.storages (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.options (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.applySettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.confirmChanges (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__handleKeyUp (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._playsound (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._onSettingsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__subscribe (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__handleVoipStatusKeyEvent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__handleKeyDown (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.isJoined (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._updateMapping (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._voipController (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.isEnabled (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__update (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__unsubscribe (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.toggleChannelConnection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.toggleMute (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__getKeyBind (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper - **IMPORTS** -> Keys (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper - **IMPORTS** -> weakref (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper - **IMPORTS** -> VOIP (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)