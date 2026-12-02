# gui.Scaleform.daapi.view.battle.shared.battle_loading

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.battle_loading
- **Objects:** 151
- **Updated:** 2026-12-02 11:00:43

## Objects

### gui.Scaleform.daapi.view.battle.shared.battle_loading

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_loading.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BaseBattleLoadingMeta", 
    "BattleLoading", 
    "BattleLoadingTipSetting", 
    "BattleReplay", 
    "DEFAULT_BATTLES_COUNT", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "IGuiLoader", 
    "ILobbyContext", 
    "ISettingsCore", 
    "_bBattleReplayLoadingShowed", 
    "_isBattleLoadingShowed", 
    "_onReplayTerminated", 
    "_setBattleLoading", 
    "absolute_import", 
    "dependency", 
    "g_replayEvents", 
    "settings_constants", 
    "text_styles", 
    "tips"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_setEventInfoPanelDataS", 
    "as_setMapIconS", 
    "as_setProgressS", 
    "as_setTipS", 
    "as_setTipTitleS", 
    "as_setVisualTipInfoS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta.as_setEventInfoPanelDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta.as_setMapIconS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta.as_setProgressS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta.as_setTipS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta.as_setTipTitleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, title)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta.as_setVisualTipInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_addArenaTypeData", 
    "_dispose", 
    "_formatTipBody", 
    "_formatTipTitle", 
    "_getBattlesCount", 
    "_getSettingsID", 
    "_getViewSettingByID", 
    "_makeVisualTipVO", 
    "_populate", 
    "_setTipsInfo", 
    "gui", 
    "invalidateArenaInfo", 
    "lobbyContext", 
    "sessionProvider", 
    "settingsCore", 
    "startControl", 
    "stopControl", 
    "updateSpaceLoadProgress"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BaseBattleLoadingMeta.BaseBattleLoadingMeta", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading._addArenaTypeData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading._formatTipBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tipBody)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading._formatTipTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tipTitleText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading._getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading._getSettingsID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadingInfo, tip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading._getViewSettingByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading._makeVisualTipVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading._setTipsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading.updateSpaceLoadProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoadingTipSetting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "OPTIONS", 
    "_getOptions", 
    "getSettingID"
  ], 
  "bases": [
    "account_helpers.settings_core.options.AccountDumpSetting"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoadingTipSetting.OPTIONS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoadingTipSetting"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoadingTipSetting._getOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoadingTipSetting"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoadingTipSetting.getSettingID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoadingTipSetting"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.DEFAULT_BATTLES_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "addVehicleInfo", 
    "getCtrlScope", 
    "invalidateArenaInfo", 
    "invalidateFogOfWarEnabledFlag", 
    "invalidateFogOfWarHiddenVehiclesFlag", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "updatePriorityChatCommand", 
    "updateTriggeredChatCommands", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IContactsController"
  ]
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Vehicles

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.updatePriorityChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, chatCommand, durationMS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.updateTriggeredChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatCommands, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore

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

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading._bBattleReplayLoadingShowed

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading._isBattleLoadingShowed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading._onReplayTerminated

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading._setBattleLoading

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.battle_loading.g_replayEvents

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

## Relationships

- gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading - **INHERITS** -> gui.Scaleform.daapi.view.meta.BaseBattleLoadingMeta.BaseBattleLoadingMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading._addArenaTypeData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading._getViewSettingByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading._formatTipTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading._makeVisualTipVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading._setTipsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading._formatTipBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading.stopControl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading._getSettingsID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading._getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading.updateSpaceLoadProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoading.startControl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta.as_setVisualTipInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta.as_setMapIconS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta.as_setProgressS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta.as_setEventInfoPanelDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta.as_setTipS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.BaseBattleLoadingMeta.as_setTipTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading - **IMPORTS** -> account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.battle_loading - **EXPOSES_RUNTIME_INSTANCE** -> ReplayEvents._ReplayEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoadingTipSetting - **INHERITS** -> account_helpers.settings_core.options.AccountDumpSetting (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoadingTipSetting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoadingTipSetting._getOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoadingTipSetting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoadingTipSetting.getSettingID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoadingTipSetting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.BattleLoadingTipSetting.OPTIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_loading.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_loading - **IMPORTS** -> helpers.tips (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.battle_loading - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)