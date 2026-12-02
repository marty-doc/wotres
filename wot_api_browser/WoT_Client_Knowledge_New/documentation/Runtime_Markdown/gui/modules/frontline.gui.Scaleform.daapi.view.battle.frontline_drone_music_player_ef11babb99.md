# frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player
- **Objects:** 155
- **Updated:** 2026-12-02 10:59:02

## Objects

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_drone_music_player.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "DroneMusicPlayer", 
    "FrontlineDroneMusicPlayer", 
    "IBattleSessionProvider", 
    "LOG_DEBUG", 
    "WWISE", 
    "_BaseCaptureCondition", 
    "_Condition", 
    "_FRONTLINE_MUSIC_STATE_GROUP", 
    "_FrontlineAlliedBaseCaptureCondition", 
    "_FrontlineBaseCaptureCondition", 
    "_FrontlineCondition", 
    "_FrontlineEnemyBaseCaptureCondition", 
    "_FrontlineMainObjectivesNumDestroyedCondition", 
    "_FrontlineMainObjectivesTotalHealthCondition", 
    "_FrontlineRespawnViewCondition", 
    "_FrontlineTimeRemainedCondition", 
    "_FrontlineZoneTransitionCondition", 
    "_MusicID", 
    "_RtpcEvents", 
    "_SEVERITY_TO_MUSIC_ID", 
    "_Severity", 
    "_TimeRemainedCondition", 
    "_delegate", 
    "_initCondition", 
    "absolute_import", 
    "dependency", 
    "partial", 
    "time", 
    "viewvalues"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.ARENA_PERIOD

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__checkFullInitialization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__checkInitialization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__isMusicCurrentlyPlaying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__isProperBattlePeroid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__onConditionChangedItself

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__playMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__stopMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._delegateToConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._initializeConditionsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arena_type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._initializeMusicData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._launchEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._playMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._playingMusicID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._setPlayingMusicID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playingMusicID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._stopMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._validateConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.addCapturingTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

**Additional Topics:** Battle Logic

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.detachedFromCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.removeTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.removeTeamsBases

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.setNoBaseCapturing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.setTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.updateDeadVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.updateTeamBasePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.updateTeamHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_FrontlineDroneMusicPlayer__setEpicMusicState", 
    "_SETTING_TO_CONDITION_MAPPING", 
    "_validateConditions", 
    "detachedFromCtrl", 
    "onDestructibleEntityHealthChanged", 
    "onRespawnVisibilityChanged", 
    "onWaypointsForPlayerActivated", 
    "setTeamBaseCaptured"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer._FrontlineDroneMusicPlayer__setEpicMusicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateGroup, currentSeverity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer._validateConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer.detachedFromCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer.onDestructibleEntityHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer.onRespawnVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer.onWaypointsForPlayerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer.setTeamBaseCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._BaseCaptureCondition__setRtpcGlobal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points, invadersCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._getRtpcInvadersCountID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._getRtpcPointsID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._getValidBaseMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._onCooldownOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._pointsToBase

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._validatePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.addCapturingTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.removeTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.removeTeamsBases

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.setNoBaseCapturing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.updateTeamBasePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition._updateValidValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.addCapturingTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, playerTeam, points, rate, timeLeft, invadersCnt, capturingStopped)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.getSeverity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.isInitialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.isSatisfied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.removeTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.removeTeamsBases

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.setTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.updateDeadVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aliveAllies, deadAllies, aliveEnemies, deadEnemies)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.updateTeamBasePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, points, rate, timeLeft, invadersCnt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.updateTeamHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alliesHP, enemiesHP, totalAlliesHP, totalEnemiesHP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FRONTLINE_MUSIC_STATE_GROUP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

STATE_epicnormandy_battle_music

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getRtpcInvadersCountID", 
    "_getRtpcPointsID", 
    "_getValidBaseMask", 
    "onDestructibleEntityHealthChanged", 
    "onRespawnVisibilityChanged", 
    "onWaypointsForPlayerActivated"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition._getRtpcInvadersCountID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition._getRtpcPointsID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition._getValidBaseMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition.onDestructibleEntityHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, destructibleEntityID, newHealth, maxHealth, atkID, atkReason, hitFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition.onRespawnVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition.onWaypointsForPlayerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waypointSectorTimeTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_validatePoints", 
    "onDestructibleEntityHealthChanged", 
    "onRespawnVisibilityChanged", 
    "onWaypointsForPlayerActivated", 
    "setTeamBaseCaptured"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition._validatePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition.onDestructibleEntityHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, destructibleEntityID, newHealth, maxHealth, atkID, atkReason, hitFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition.onRespawnVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition.onWaypointsForPlayerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waypointSectorTimeTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition.setTeamBaseCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, playerTeam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "onDestructibleEntityHealthChanged", 
    "onRespawnVisibilityChanged", 
    "onWaypointsForPlayerActivated"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition.onDestructibleEntityHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, destructibleEntityID, newHealth, maxHealth, atkID, atkReason, hitFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition.onRespawnVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition.onWaypointsForPlayerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waypointSectorTimeTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getRtpcInvadersCountID", 
    "_getRtpcPointsID", 
    "_getValidBaseMask", 
    "onDestructibleEntityHealthChanged", 
    "onRespawnVisibilityChanged", 
    "onWaypointsForPlayerActivated"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition._getRtpcInvadersCountID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition._getRtpcPointsID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition._getValidBaseMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition.onDestructibleEntityHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, destructibleEntityID, newHealth, maxHealth, atkID, atkReason, hitFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition.onRespawnVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition.onWaypointsForPlayerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waypointSectorTimeTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesNumDestroyedCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onDestructibleEntityHealthChanged"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesNumDestroyedCondition.onDestructibleEntityHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesNumDestroyedCondition"
}

**Additional Topics:** Damage and Destruction

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesTotalHealthCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onDestructibleEntityHealthChanged"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesTotalHealthCondition.onDestructibleEntityHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesTotalHealthCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineRespawnViewCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onRespawnVisibilityChanged"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineRespawnViewCondition.onRespawnVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineRespawnViewCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_FrontlineTimeRemainedCondition__onEpicTimeRemainedCooldownOver", 
    "_isCriticalAchieved", 
    "dispose", 
    "onDestructibleEntityHealthChanged", 
    "onRespawnVisibilityChanged", 
    "onWaypointsForPlayerActivated"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition._FrontlineTimeRemainedCondition__onEpicTimeRemainedCooldownOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition._isCriticalAchieved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition.onDestructibleEntityHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, destructibleEntityID, newHealth, maxHealth, atkID, atkReason, hitFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition.onRespawnVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition.onWaypointsForPlayerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waypointSectorTimeTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineZoneTransitionCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onWaypointsForPlayerActivated"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineZoneTransitionCondition.onWaypointsForPlayerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineZoneTransitionCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._MusicID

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._RtpcEvents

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Severity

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition._isCriticalAchieved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition._period

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition._totalTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition.setTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._delegate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._initCondition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.partial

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition.setPeriod (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition._period (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition.setTotalTime (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition._totalTime (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition._isCriticalAchieved (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition.setTeamBaseCaptured (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition.onDestructibleEntityHealthChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition._validatePoints (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition.onRespawnVisibilityChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition.onWaypointsForPlayerActivated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition - **INHERITS** -> gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition - **INHERITS** -> gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition._updateValidValue (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.setTotalTime (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.updateDeadVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.removeTeamBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.isInitialized (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.updateTeamHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.addCapturingTeamBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.updateTeamBasePoints (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.isSatisfied (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.removeTeamsBases (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.getSeverity (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player - **IMPORTS** -> WWISE (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesTotalHealthCondition - **INHERITS** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesTotalHealthCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesTotalHealthCondition.onDestructibleEntityHealthChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition - **INHERITS** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition._getValidBaseMask (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition._getRtpcInvadersCountID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition.onRespawnVisibilityChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition._getRtpcPointsID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition.onWaypointsForPlayerActivated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition.onDestructibleEntityHealthChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition._isCriticalAchieved (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition.dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition.onRespawnVisibilityChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition.onWaypointsForPlayerActivated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition._FrontlineTimeRemainedCondition__onEpicTimeRemainedCooldownOver (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition.onDestructibleEntityHealthChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._RtpcEvents - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineZoneTransitionCondition - **INHERITS** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineZoneTransitionCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineZoneTransitionCondition.onWaypointsForPlayerActivated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **INHERITS** -> gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **INHERITS** -> gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **INHERITS** -> gui.battle_control.view_components.IViewComponentsCtrlListener (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._delegateToConditions (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.removeTeamBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.updateTeamHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.arenaLoadCompleted (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._playMusic (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__isProperBattlePeroid (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__checkInitialization (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__isMusicCurrentlyPlaying (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._initializeConditionsData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.detachedFromCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._initializeMusicData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__checkFullInitialization (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._validateConditions (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__playMusic (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._launchEvent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._stopMusic (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._playingMusicID (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.updateTeamBasePoints (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._setPlayingMusicID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__onConditionChangedItself (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.setNoBaseCapturing (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.setPeriod (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.setTotalTime (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.updateDeadVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.addCapturingTeamBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.removeTeamsBases (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__stopMusic (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition.onDestructibleEntityHealthChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition.onRespawnVisibilityChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition.onWaypointsForPlayerActivated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Severity - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._getValidBaseMask (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._onCooldownOver (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.removeTeamBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._getRtpcInvadersCountID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._BaseCaptureCondition__setRtpcGlobal (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._getRtpcPointsID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.addCapturingTeamBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.updateTeamBasePoints (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._pointsToBase (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.removeTeamsBases (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.setNoBaseCapturing (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._validatePoints (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._MusicID - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineRespawnViewCondition - **INHERITS** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineRespawnViewCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineRespawnViewCondition.onRespawnVisibilityChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer.setTeamBaseCaptured (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer._validateConditions (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer.onRespawnVisibilityChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer.onWaypointsForPlayerActivated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer.onDestructibleEntityHealthChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer.detachedFromCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer._FrontlineDroneMusicPlayer__setEpicMusicState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player - **IMPORTS** -> time (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesNumDestroyedCondition - **INHERITS** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesNumDestroyedCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesNumDestroyedCondition.onDestructibleEntityHealthChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition - **INHERITS** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition._getValidBaseMask (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition._getRtpcInvadersCountID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition.onRespawnVisibilityChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition._getRtpcPointsID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition.onWaypointsForPlayerActivated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition.onDestructibleEntityHealthChanged (Runtime class dictionary)