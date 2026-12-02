# gui.Scaleform.daapi.view.battle.classic.players_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.classic.players_panel
- **Objects:** 116
- **Updated:** 2026-12-02 11:00:42

## Objects

### gui.Scaleform.daapi.view.battle.classic.players_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "GAME", 
    "IAbstractPeriodView", 
    "IBattleCommunicationsSettings", 
    "IBattleFieldListener", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "LOG_ERROR", 
    "PLAYERS_PANEL_STATE", 
    "PLAYER_PANEL_SETTINGS_TO_HP_STATE", 
    "PlayerPanelStateSetting", 
    "PlayersPanel", 
    "PlayersPanelMeta", 
    "VehicleHPInPlayersPanelSetting", 
    "_PLAYERS_PANEL_STATE_RANGE", 
    "absolute_import", 
    "avatar_getter", 
    "convertSettingToFeatures", 
    "dependency", 
    "events", 
    "normalizeHealthPercent"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.battle.classic.players_panel.GAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView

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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.hideCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.hideTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.setAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.setCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.setTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.updateBattleCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "fini", 
    "init", 
    "isEnabled", 
    "onChanged", 
    "showBaseMarkers", 
    "showCalloutMessages", 
    "showCommendationsFeedbackOnReceive", 
    "showInPlayerList", 
    "showLocationMarkers", 
    "showStickyMarkers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showBaseMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showCalloutMessages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showInPlayerList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showLocationMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showStickyMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener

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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener.updateDeadVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aliveAllies, deadAllies, aliveEnemies, deadEnemies)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener.updateTeamHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alliesHP, enemiesHP, totalAlliesHP, totalEnemiesHP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener.updateVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newHealth, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore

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

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PLAYERS_PANEL_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "ALWAYS_SHOW_HP", 
    "BASE_STATES", 
    "BASE_STATES_NO_BADGES", 
    "EPIC_RANDOM_SINGLE_COLUMN_MEDIUM_PLAYER", 
    "EPIC_RANDOM_SINGLE_COLUMN_MEDIUM_TANK", 
    "EPIC_RANDOM_THREE_COLUMN_BUTTON", 
    "EPIC_RANDOM_THREE_COLUMN_HIDDEN", 
    "EPIC_RANDOM_THREE_COLUMN_MEDIUM_PLAYER", 
    "EPIC_RANDOM_THREE_COLUMN_MEDIUM_PLAYER_SECOND_FOCUS", 
    "EPIC_RANDOM_THREE_COLUMN_MEDIUM_PLAYER_THIRD_FOCUS", 
    "EPIC_RANDOM_THREE_COLUMN_MEDIUM_TANK", 
    "EPIC_RANDOM_THREE_COLUMN_MEDIUM_TANK_SECOND_FOCUS", 
    "EPIC_RANDOM_THREE_COLUMN_MEDIUM_TANK_THIRD_FOCUS", 
    "EPIC_RANDOM_THREE_COLUMN_SHORT", 
    "EPIC_RANDOM_THREE_COLUMN_SHORT_SECOND_FOCUS", 
    "EPIC_RANDOM_THREE_COLUMN_SHORT_THIRD_FOCUS", 
    "EXTENDED_STATES", 
    "FULL", 
    "FULL_NO_BADGES", 
    "HIDDEN", 
    "LONG", 
    "LONG_NO_BADGES", 
    "MEDIUM", 
    "MEDIUM_NO_BADGES", 
    "NEVER_SHOW_HP", 
    "NONE", 
    "SHORT", 
    "SHORT_NO_BADGES", 
    "SHOW_HP_ON_ALT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayerPanelStateSetting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "read", 
    "settingsCore", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayerPanelStateSetting.read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayerPanelStateSetting"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayerPanelStateSetting.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayerPanelStateSetting"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_PlayersPanel__onBattleCommunicationSettingsChanged", 
    "_PlayersPanel__onSettingsChanged", 
    "_PlayersPanel__setMode", 
    "_dispose", 
    "_handleNextMode", 
    "_handleShowExtendedInfo", 
    "_populate", 
    "battleCommunications", 
    "guiSessionProvider", 
    "setInitialMode", 
    "setLargeMode", 
    "settingsCore", 
    "switchToOtherPlayer", 
    "tryToSetPanelModeByMouse", 
    "updateVehicleHealth"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener", 
    "gui.Scaleform.daapi.view.meta.PlayersPanelMeta.PlayersPanelMeta", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._PlayersPanel__onBattleCommunicationSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._PlayersPanel__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._PlayersPanel__setMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._handleNextMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._handleShowExtendedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel.setInitialMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel.setLargeMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel.switchToOtherPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel.tryToSetPanelModeByMouse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, panelMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel.updateVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newHealth, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "as_setChatCommandsVisibilityS", 
    "as_setOverrideExInfoS", 
    "as_setPanelHPBarVisibilityStateS", 
    "as_setPanelModeS", 
    "as_setPlayerHPS", 
    "switchToOtherPlayer", 
    "tryToSetPanelModeByMouse"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.as_setChatCommandsVisibilityS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.as_setOverrideExInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exOverrideInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.as_setPanelHPBarVisibilityStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.as_setPanelModeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.as_setPlayerHPS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAlly, index, percent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.switchToOtherPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.tryToSetPanelModeByMouse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, panelMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "Options", 
    "_getOptions", 
    "getDefaultValue"
  ], 
  "bases": [
    "account_helpers.settings_core.options.StorageAccountSetting"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting.Options

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting._getOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting.getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.convertSettingToFeatures

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.normalizeHealthPercent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (health, maxHealth)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayerPanelStateSetting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayerPanelStateSetting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.PlayerPanelStateSetting.write (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayerPanelStateSetting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.PlayerPanelStateSetting.read (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PLAYERS_PANEL_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel - **INHERITS** -> gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.PlayersPanelMeta.PlayersPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel.setLargeMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._PlayersPanel__onBattleCommunicationSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._handleNextMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel.tryToSetPanelModeByMouse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._PlayersPanel__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._PlayersPanel__setMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel.switchToOtherPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel.updateVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._handleShowExtendedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel.setInitialMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting - **INHERITS** -> account_helpers.settings_core.options.StorageAccountSetting (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting.getDefaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting._getOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting.Options (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showCalloutMessages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showInPlayerList (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.isEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showBaseMarkers (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showStickyMarkers (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showLocationMarkers (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.as_setPanelHPBarVisibilityStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.as_setOverrideExInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.tryToSetPanelModeByMouse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.as_setPlayerHPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.as_setPanelModeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.switchToOtherPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.as_setChatCommandsVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.hideTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.setTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.hideCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.setCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.updateBattleCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.setAdditionalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.setState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.players_panel.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener.updateVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener.updateDeadVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener.updateTeamHealth (Runtime class dictionary)