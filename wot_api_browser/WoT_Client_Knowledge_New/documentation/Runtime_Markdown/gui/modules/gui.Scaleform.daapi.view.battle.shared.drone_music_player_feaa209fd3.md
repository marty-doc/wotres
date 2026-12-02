# gui.Scaleform.daapi.view.battle.shared.drone_music_player

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.drone_music_player
- **Objects:** 180
- **Updated:** 2026-12-02 11:00:46

## Objects

### gui.Scaleform.daapi.view.battle.shared.drone_music_player

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "ARENA_GUI_TYPE_LABEL", 
    "ARENA_PERIOD", 
    "BigWorld", 
    "CONST_CONTAINER", 
    "DroneMusicPlayer", 
    "Event", 
    "IAbstractPeriodView", 
    "IArenaLoadController", 
    "IBattleFieldListener", 
    "IBattleSessionProvider", 
    "ISpecialSoundCtrl", 
    "ITeamBasesListener", 
    "IViewComponentsCtrlListener", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "MUSIC_ID_TO_SEVERITY", 
    "SoundGroups", 
    "TYPE_CHECKING", 
    "WWISE", 
    "_AlliedBaseCaptureCondition", 
    "_AlliesHPCondition", 
    "_BaseCaptureCondition", 
    "_Condition", 
    "_DeadAlliesCondition", 
    "_DeadEnemiesCondition", 
    "_DeadVehiclesCondition", 
    "_EnemiesHPCondition", 
    "_EnemyBaseCaptureCondition", 
    "_MusicID", 
    "_RtpcEvents", 
    "_Severity", 
    "_TeamHPCondition", 
    "_TimeRemainedCondition", 
    "_delegate", 
    "_initCondition", 
    "absolute_import", 
    "dependency", 
    "division", 
    "partial", 
    "team_bases_ctrl", 
    "time", 
    "viewitems", 
    "viewvalues", 
    "wraps"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ARENA_GUI_TYPE_LABEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "LABELS"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ARENA_PERIOD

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

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_DroneMusicPlayer__checkFullInitialization", 
    "_DroneMusicPlayer__checkInitialization", 
    "_DroneMusicPlayer__isMusicCurrentlyPlaying", 
    "_DroneMusicPlayer__isProperBattlePeroid", 
    "_DroneMusicPlayer__onConditionChangedItself", 
    "_DroneMusicPlayer__playMusic", 
    "_DroneMusicPlayer__specialSounds", 
    "_DroneMusicPlayer__stopMusic", 
    "_SETTING_TO_CONDITION_MAPPING", 
    "_delegateToConditions", 
    "_initializeConditionsData", 
    "_initializeMusicData", 
    "_launchEvent", 
    "_playMusic", 
    "_playingMusicID", 
    "_setPlayingMusicID", 
    "_stopMusic", 
    "_validateConditions", 
    "addCapturingTeamBase", 
    "arenaLoadCompleted", 
    "detachedFromCtrl", 
    "removeTeamBase", 
    "removeTeamsBases", 
    "sessionProvider", 
    "setNoBaseCapturing", 
    "setPeriod", 
    "setTotalTime", 
    "updateDeadVehicles", 
    "updateTeamBasePoints", 
    "updateTeamHealth"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
    "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener", 
    "gui.battle_control.view_components.IViewComponentsCtrlListener", 
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__checkFullInitialization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__checkInitialization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__isMusicCurrentlyPlaying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__isProperBattlePeroid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__onConditionChangedItself

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__playMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__stopMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._delegateToConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._initializeConditionsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arena_type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._initializeMusicData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._launchEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._playMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._playingMusicID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._setPlayingMusicID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playingMusicID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._stopMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._validateConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.addCapturingTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.detachedFromCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.removeTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.removeTeamsBases

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.setNoBaseCapturing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.setTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.updateDeadVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.updateTeamBasePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.updateTeamHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "hideCountdown", 
    "hideTotalTime", 
    "setAdditionalInfo", 
    "setCountdown", 
    "setPeriod", 
    "setState", 
    "setTotalTime", 
    "updateBattleCtx"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.hideCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.hideTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.setAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.setCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.setTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.updateBattleCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaLoadCompleted", 
    "getCtrlScope", 
    "spaceLoadCompleted", 
    "spaceLoadStarted", 
    "updateSpaceLoadProgress"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController.spaceLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController.spaceLoadStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController.updateSpaceLoadProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "updateDeadVehicles", 
    "updateTeamHealth", 
    "updateVehicleHealth"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener.updateDeadVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aliveAllies, deadAllies, aliveEnemies, deadEnemies)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener.updateTeamHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alliesHP, enemiesHP, totalAlliesHP, totalEnemiesHP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener.updateVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newHealth, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaMusicSetup", 
    "checkTagForSpecialVoice", 
    "getVoiceoverByTankmanTagOrVehicle", 
    "getVoiceoverSpecialModesByTag", 
    "setPlayerVehicle", 
    "specialVoice"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.arenaMusicSetup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Battle Logic

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.checkTagForSpecialVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Vehicles

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.specialVoice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "addCapturedTeamBase", 
    "addCapturingTeamBase", 
    "blockTeamBaseCapturing", 
    "removeTeamBase", 
    "removeTeamsBases", 
    "setNoBaseCapturing", 
    "setOffsetForEnemyPoints", 
    "setTeamBaseCaptured", 
    "stopTeamBaseCapturing", 
    "updateTeamBasePoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.addCapturedTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, playerTeam, timeLeft, invadersCnt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.addCapturingTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, playerTeam, points, rate, timeLeft, invadersCnt, capturingStopped)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.blockTeamBaseCapturing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.removeTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.removeTeamsBases

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.setNoBaseCapturing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.setOffsetForEnemyPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.setTeamBaseCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, playerTeam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.stopTeamBaseCapturing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.updateTeamBasePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, points, rate, timeLeft, invadersCnt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IViewComponentsCtrlListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "detachedFromCtrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IViewComponentsCtrlListener.detachedFromCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IViewComponentsCtrlListener"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getRtpcInvadersCountID", 
    "_getRtpcPointsID", 
    "_getValidBaseMask"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition._getRtpcInvadersCountID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition._getRtpcPointsID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition._getValidBaseMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliesHPCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "updateTeamHealth"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliesHPCondition.updateTeamHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alliesHP, enemiesHP, totalAlliesHP, totalEnemiesHP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliesHPCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_BaseCaptureCondition__setRtpcGlobal", 
    "_getRtpcInvadersCountID", 
    "_getRtpcPointsID", 
    "_getValidBaseMask", 
    "_onCooldownOver", 
    "_pointsToBase", 
    "_validatePoints", 
    "addCapturingTeamBase", 
    "dispose", 
    "removeTeamBase", 
    "removeTeamsBases", 
    "setNoBaseCapturing", 
    "updateTeamBasePoints"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._BaseCaptureCondition__setRtpcGlobal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points, invadersCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._getRtpcInvadersCountID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._getRtpcPointsID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._getValidBaseMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._onCooldownOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._pointsToBase

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._validatePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.addCapturingTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.removeTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.removeTeamsBases

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.setNoBaseCapturing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.updateTeamBasePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_updateValidValue", 
    "addCapturingTeamBase", 
    "dispose", 
    "getSeverity", 
    "isInitialized", 
    "isSatisfied", 
    "removeTeamBase", 
    "removeTeamsBases", 
    "setTotalTime", 
    "updateDeadVehicles", 
    "updateTeamBasePoints", 
    "updateTeamHealth"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
    "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition._updateValidValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.addCapturingTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, playerTeam, points, rate, timeLeft, invadersCnt, capturingStopped)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.getSeverity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.isInitialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.isSatisfied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.removeTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.removeTeamsBases

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.setTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.updateDeadVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aliveAllies, deadAllies, aliveEnemies, deadEnemies)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.updateTeamBasePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, points, rate, timeLeft, invadersCnt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.updateTeamHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alliesHP, enemiesHP, totalAlliesHP, totalEnemiesHP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadAlliesCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "updateDeadVehicles"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadAlliesCondition.updateDeadVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aliveAllies, deadAllies, aliveEnemies, deadEnemies)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadAlliesCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadEnemiesCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "updateDeadVehicles"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadEnemiesCondition.updateDeadVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aliveAllies, deadAllies, aliveEnemies, deadEnemies)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadEnemiesCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_isCriticalAchieved", 
    "updateDeadVehicles"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition._isCriticalAchieved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dead, total)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition.updateDeadVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemiesHPCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "updateTeamHealth"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemiesHPCondition.updateTeamHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alliesHP, enemiesHP, totalAlliesHP, totalEnemiesHP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemiesHPCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getRtpcInvadersCountID", 
    "_getRtpcPointsID", 
    "_getValidBaseMask"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition._getRtpcInvadersCountID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition._getRtpcPointsID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition._getValidBaseMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._MusicID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "INTENSIVE", 
    "RELAXED", 
    "STOP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._RtpcEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALLIES_BASE_POINTS_CAPTURING", 
    "ALLIES_INVADERS_COUNT", 
    "ENEMIES_BASE_POINTS_CAPTURING", 
    "ENEMIES_INVADERS_COUNT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Severity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NONE", 
    "VERY_HIGH"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_isCriticalAchieved", 
    "updateTeamHealth"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition._isCriticalAchieved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentHP, totalHP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition.updateTeamHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_isCriticalAchieved", 
    "_period", 
    "_totalTime", 
    "setPeriod", 
    "setTotalTime"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition._isCriticalAchieved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition._period

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition._totalTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition.setTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._delegate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._initCondition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition._period (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition.setTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition._totalTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition._isCriticalAchieved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._getValidBaseMask (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._onCooldownOver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.removeTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._getRtpcInvadersCountID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._BaseCaptureCondition__setRtpcGlobal (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._getRtpcPointsID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.addCapturingTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.updateTeamBasePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._pointsToBase (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.removeTeamsBases (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.setNoBaseCapturing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._validatePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition.updateDeadVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition._isCriticalAchieved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition - **INHERITS** -> gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition - **INHERITS** -> gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition._updateValidValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.setTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.updateDeadVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.removeTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.isInitialized (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.updateTeamHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.addCapturingTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.updateTeamBasePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.isSatisfied (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.removeTeamsBases (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.getSeverity (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition._getValidBaseMask (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition._getRtpcPointsID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition._getRtpcInvadersCountID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliesHPCondition - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliesHPCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliesHPCondition.updateTeamHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition._getValidBaseMask (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition._getRtpcPointsID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition._getRtpcInvadersCountID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener.updateVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener.updateDeadVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener.updateTeamHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController.spaceLoadStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController.getCtrlScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController.arenaLoadCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController.spaceLoadCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController.updateSpaceLoadProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadEnemiesCondition - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadEnemiesCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadEnemiesCondition.updateDeadVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition.updateTeamHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition._isCriticalAchieved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._RtpcEvents - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemiesHPCondition - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemiesHPCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemiesHPCondition.updateTeamHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **INHERITS** -> gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **INHERITS** -> gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **INHERITS** -> gui.battle_control.view_components.IViewComponentsCtrlListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._delegateToConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.removeTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.updateTeamHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.arenaLoadCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._playMusic (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__isProperBattlePeroid (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__checkInitialization (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__isMusicCurrentlyPlaying (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._initializeConditionsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.detachedFromCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._initializeMusicData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__checkFullInitialization (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._validateConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__playMusic (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._launchEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._stopMusic (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._playingMusicID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.updateTeamBasePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._setPlayingMusicID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__onConditionChangedItself (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.setNoBaseCapturing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.setTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.updateDeadVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.addCapturingTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.removeTeamsBases (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__stopMusic (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Severity - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IViewComponentsCtrlListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IViewComponentsCtrlListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IViewComponentsCtrlListener.detachedFromCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.setTeamBaseCaptured (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.stopTeamBaseCapturing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.addCapturedTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.removeTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.blockTeamBaseCapturing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.setOffsetForEnemyPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.addCapturingTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.updateTeamBasePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.removeTeamsBases (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.setNoBaseCapturing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player - **IMPORTS** -> gui.battle_control.controllers.team_bases_ctrl (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.hideTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.setTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.hideCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.setCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.updateBattleCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.setAdditionalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.setState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._MusicID - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player - **IMPORTS** -> time (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadAlliesCondition - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadAlliesCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadAlliesCondition.updateDeadVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.specialVoice (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.arenaMusicSetup (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.checkTagForSpecialVoice (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player - **IMPORTS** -> Event (Runtime module namespace reference)