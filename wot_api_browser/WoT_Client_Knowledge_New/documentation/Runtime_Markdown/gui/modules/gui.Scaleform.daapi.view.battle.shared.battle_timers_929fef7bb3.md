# gui.Scaleform.daapi.view.battle.shared.battle_timers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.battle_timers
- **Objects:** 115
- **Updated:** 2026-12-02 11:00:44

## Objects

### gui.Scaleform.daapi.view.battle.shared.battle_timers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_timers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BattleTimer", 
    "BattleTimerMeta", 
    "COUNTDOWN_STATE", 
    "CommandMapping", 
    "EVENT_BUS_SCOPE", 
    "GameplayStateID", 
    "IAbstractPeriodView", 
    "IBattleSessionProvider", 
    "IGameplayLogic", 
    "PREBATTLE_TIMER", 
    "PreBattleTimer", 
    "PrebattleTimerMeta", 
    "R", 
    "SoundGroups", 
    "_BATTLE_END_TIME", 
    "_WWISE_EVENTS", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "events", 
    "g_playerEvents", 
    "getReadableKey", 
    "logging"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_BattleTimer__checkEndWarningStatus", 
    "_BattleTimer__onShowDeathScreen", 
    "_BattleTimer__onVehicleLeaveWorld", 
    "_BattleTimer__stopTicking", 
    "_BattleTimer__validateEndingSoonTime", 
    "_callWWISE", 
    "_dispose", 
    "_populate", 
    "_sendTime", 
    "_setColor", 
    "_startTicking", 
    "arenaVisitor", 
    "destroy", 
    "getRoundLength", 
    "hideTotalTime", 
    "sessionProvider", 
    "setState", 
    "setTotalTime", 
    "showTotalTime"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattleTimerMeta.BattleTimerMeta", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer._BattleTimer__checkEndWarningStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer._BattleTimer__onShowDeathScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer._BattleTimer__onVehicleLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer._BattleTimer__stopTicking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer"
}

**Additional Topics:** Timers and Scheduling

### gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer._BattleTimer__validateEndingSoonTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer._callWWISE

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wwiseEventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer._sendTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer._setColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer._startTicking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer"
}

**Additional Topics:** Timers and Scheduling

### gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer.getRoundLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer.hideTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer.setTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer.showTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setColorS", 
    "as_setTotalTimeS", 
    "as_showBattleTimerS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimerMeta.as_setColorS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criticalColor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimerMeta.as_setTotalTimeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minutes, seconds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimerMeta.as_showBattleTimerS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.COUNTDOWN_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "START", 
    "STOP", 
    "UNDEFINED", 
    "VISIBLE", 
    "WAIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.battle.shared.battle_timers.GameplayStateID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "ACCOUNT", 
    "ACCOUNT_ENTERING", 
    "ACCOUNT_EXITING", 
    "ACCOUNT_SHOW_GUI", 
    "AVATAR", 
    "AVATAR_ARENA_INFO", 
    "AVATAR_ARENA_LOADED", 
    "AVATAR_ENTERING", 
    "AVATAR_EXITING", 
    "AVATAR_SHOW_GUI", 
    "BATTLE", 
    "BATTLE_REPLAY", 
    "BATTLE_REPLAY_FINISHED", 
    "BATTLE_REPLAY_LOADING", 
    "BATTLE_REPLAY_NEXT", 
    "BATTLE_REPLAY_PLAYING", 
    "BATTLE_REPLAY_REWIND", 
    "BATTLE_REPLAY_STARTING", 
    "BATTLE_REPLAY_VERSION_DIFFERS", 
    "LOGIN", 
    "OFFLINE", 
    "ONLINE", 
    "PREBATTLE", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_LOADING", 
    "SERVER_REPLAY_ENTERING", 
    "SERVER_REPLAY_EXITING", 
    "SYNCHRONIZATION", 
    "WAITING_MAIN_LOOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView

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

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView.hideCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView.hideTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView.setAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView.setCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView.setTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView.updateBattleCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.addOneshotObserver

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.addStateEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.addStateExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.addStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.goToLoginByDisconnectRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.goToLoginByError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.goToLoginByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.goToLoginByKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.goToLoginByRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.quitFromGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.removeStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic"
}

**Additional Topics:** Timers and Scheduling

### gui.Scaleform.daapi.view.battle.shared.battle_timers.PREBATTLE_TIMER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "COMP7_PREBATTLE_INFO_VIEW_LINKAGE", 
    "QP_ANIM_FLAG_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_PreBattleTimer__callWWISE", 
    "_PreBattleTimer__gameplayLogic", 
    "_PreBattleTimer__handleBattleLoading", 
    "_PreBattleTimer__onMappingChanged", 
    "_dispose", 
    "_getWinConditionText", 
    "_onPersonalQuestConditionsUpdate", 
    "_onPrebattleHighlightsStart", 
    "_onShowInfo", 
    "_populate", 
    "onHideInfo", 
    "onShowInfo", 
    "updateBattleCtx"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer._PreBattleTimer__callWWISE

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wwiseEventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer._PreBattleTimer__handleBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer._PreBattleTimer__onMappingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer._getWinConditionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer._onPersonalQuestConditionsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer._onPrebattleHighlightsStart

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer._onShowInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer.onHideInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer.onShowInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer.updateBattleCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.PrebattleTimerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_addInfoS", 
    "as_setInfoHintS", 
    "as_showInfoS", 
    "onHideInfo", 
    "onShowInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.PrebattleTimerMeta.as_addInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, linkage, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.PrebattleTimerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.PrebattleTimerMeta.as_setInfoHintS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.PrebattleTimerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.PrebattleTimerMeta.as_showInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.PrebattleTimerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.PrebattleTimerMeta.onHideInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.PrebattleTimerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.PrebattleTimerMeta.onShowInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_timers.PrebattleTimerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.R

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

### gui.Scaleform.daapi.view.battle.shared.battle_timers._BATTLE_END_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers._WWISE_EVENTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BATTLE_ENDING_SOON", 
    "COUNTDOWN_TICKING", 
    "FLAG_APPEAR", 
    "FLAG_DISAPPEAR", 
    "STOP_TICKING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers._logger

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

### gui.Scaleform.daapi.view.battle.shared.battle_timers.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.Scaleform.daapi.view.battle.shared.battle_timers.getReadableKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.battle_timers.PREBATTLE_TIMER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer - **INHERITS** -> gui.Scaleform.daapi.view.meta.BattleTimerMeta.BattleTimerMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer._BattleTimer__onVehicleLeaveWorld (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer.hideTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer._setColor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer._callWWISE (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer._BattleTimer__checkEndWarningStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer._BattleTimer__validateEndingSoonTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer._sendTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer.getRoundLength (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer._BattleTimer__onShowDeathScreen (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer._startTicking (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer.setTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer._BattleTimer__stopTicking (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer.setState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer.showTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.battle_timers - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.battle_timers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.battle_timers - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.battle_timers - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.tick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.GameplayStateID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_timers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimerMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimerMeta.as_setTotalTimeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimerMeta.as_setColorS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimerMeta.as_showBattleTimerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView.hideTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView.setTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView.hideCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView.setCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView.updateBattleCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView.setAdditionalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IAbstractPeriodView.setState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.PrebattleTimerMeta - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.PrebattleTimerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.PrebattleTimerMeta.as_showInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.PrebattleTimerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.PrebattleTimerMeta.as_addInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.PrebattleTimerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.PrebattleTimerMeta.onHideInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.PrebattleTimerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.PrebattleTimerMeta.as_setInfoHintS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.PrebattleTimerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.PrebattleTimerMeta.onShowInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.COUNTDOWN_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_timers - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer - **INHERITS** -> gui.Scaleform.daapi.view.meta.PrebattleTimerMeta.PrebattleTimerMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer._onPersonalQuestConditionsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer.onHideInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer._PreBattleTimer__callWWISE (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer._onPrebattleHighlightsStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer.onShowInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer._PreBattleTimer__handleBattleLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer._onShowInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer._getWinConditionText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer.updateBattleCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer._PreBattleTimer__onMappingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_timers._WWISE_EVENTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)