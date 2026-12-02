# gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base
- **Objects:** 122
- **Updated:** 2026-12-02 11:00:51

## Objects

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/prebattle_timers/timer_base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "COUNTDOWN_STATE", 
    "EVENT_BUS_SCOPE", 
    "IAbstractPeriodView", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "PreBattleTimerBase", 
    "PrebattleTimerBaseMeta", 
    "R", 
    "_STATE_TO_MESSAGE", 
    "_TIMER_ANIMATION_SHIFT", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "events", 
    "i18n"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ARENA_PERIOD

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

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.COUNTDOWN_STATE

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

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView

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

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.hideCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.hideTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.setAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.setCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.setTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.updateBattleCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController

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

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Vehicles

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.updatePriorityChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, chatCommand, durationMS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.updateTriggeredChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatCommands, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext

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

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_PreBattleTimerBase__setTimeShiftCallback", 
    "_PreBattleTimerBase__updateTimer", 
    "_clearTimeShiftCallback", 
    "_dispose", 
    "_getMessage", 
    "_isDisplayWinCondition", 
    "_onHideAll", 
    "_onPrebattleHighlightsClose", 
    "_onPrebattleHighlightsStart", 
    "_populate", 
    "getControllerID", 
    "hideCountdown", 
    "lobbyContext", 
    "sessionProvider", 
    "setCountdown", 
    "setPeriod", 
    "updateBattleCtx"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.PrebattleTimerBaseMeta.PrebattleTimerBaseMeta", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._PreBattleTimerBase__setTimeShiftCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._PreBattleTimerBase__updateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._clearTimeShiftCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._isDisplayWinCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._onHideAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._onPrebattleHighlightsClose

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._onPrebattleHighlightsStart

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase.hideCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase.setCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase.updateBattleCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_hideAllS", 
    "as_setMessageS", 
    "as_setTimerS", 
    "as_setWinConditionTextS", 
    "as_togglePreBattleHighlightsVisibilityS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta.as_hideAllS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, useAnim)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta.as_setMessageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta.as_setTimerS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta.as_setWinConditionTextS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, winCondition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta.as_togglePreBattleHighlightsVisibilityS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta"
}

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.R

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

### gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base._TIMER_ANIMATION_SHIFT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase - **INHERITS** -> gui.Scaleform.daapi.view.meta.PrebattleTimerBaseMeta.PrebattleTimerBaseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._isDisplayWinCondition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._onHideAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._PreBattleTimerBase__updateTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._PreBattleTimerBase__setTimeShiftCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase.getControllerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase.setCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._clearTimeShiftCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase.updateBattleCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._getMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._onPrebattleHighlightsStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase.hideCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase._onPrebattleHighlightsClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.hideTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.setTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.hideCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.setCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.updateBattleCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.setAdditionalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IAbstractPeriodView.setState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta.as_setMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta.as_togglePreBattleHighlightsVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta.as_setTimerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta.as_hideAllS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PrebattleTimerBaseMeta.as_setWinConditionTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.COUNTDOWN_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)