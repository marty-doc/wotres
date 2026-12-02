# frontline.gui.battle_control.controllers.base_respawn_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/frontline.gui.battle_control.controllers.base_respawn_ctrl
- **Objects:** 129
- **Updated:** 2026-12-02 10:59:07

## Objects

### frontline.gui.battle_control.controllers.base_respawn_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BaseRespawnsController", 
    "BattleCooldownManager", 
    "BigWorld", 
    "Event", 
    "IBattleSessionProvider", 
    "IRespawnView", 
    "IVehiclePostProgressionController", 
    "LOG_ERROR", 
    "REQUEST_COOLDOWN", 
    "ViewComponentsController", 
    "_RESPAWN_SOUND_ID", 
    "_RespawnInfo", 
    "_SWITCH_SETUPS_ACTION", 
    "_Vehicle", 
    "absolute_import", 
    "defaultdict", 
    "dependency", 
    "g_playerEvents", 
    "getSoundNotifications", 
    "namedtuple", 
    "unpackVehSetupsIndexes", 
    "vehicles"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BATTLE_CTRL_ID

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 61, 
  "attribute_names": [
    "_BaseRespawnsController__battleCtx", 
    "_BaseRespawnsController__battleSession", 
    "_BaseRespawnsController__clearRespawnSoundNotificationCallback", 
    "_BaseRespawnsController__cooldowns", 
    "_BaseRespawnsController__cooldownsManager", 
    "_BaseRespawnsController__eManager", 
    "_BaseRespawnsController__hide", 
    "_BaseRespawnsController__isShowUiAllowed", 
    "_BaseRespawnsController__isUIInited", 
    "_BaseRespawnsController__isUiShown", 
    "_BaseRespawnsController__limits", 
    "_BaseRespawnsController__onRoundFinished", 
    "_BaseRespawnsController__playerRespawnLives", 
    "_BaseRespawnsController__postProgressionCtrl", 
    "_BaseRespawnsController__refresh", 
    "_BaseRespawnsController__respawnInfo", 
    "_BaseRespawnsController__respawnSoundNotificationCallbackID", 
    "_BaseRespawnsController__respawnSoundNotificationRequest", 
    "_BaseRespawnsController__setRespawnSoundNotificationCallback", 
    "_BaseRespawnsController__setShowUiAllowed", 
    "_BaseRespawnsController__setupsIndexes", 
    "_BaseRespawnsController__startTimer", 
    "_BaseRespawnsController__stopTimer", 
    "_BaseRespawnsController__timerCallback", 
    "_BaseRespawnsController__triggerRespawnSoundNotification", 
    "_BaseRespawnsController__updateRespawnInfoExt", 
    "_BaseRespawnsController__vehicles", 
    "_show", 
    "chooseVehicleForRespawn", 
    "getControllerID", 
    "getLimits", 
    "isRespawnVisible", 
    "movingToRespawn", 
    "onPlayerRespawnLivesUpdated", 
    "onRespawnInfoUpdated", 
    "onRespawnVehiclesUpdated", 
    "onRespawnVisibilityChanged", 
    "onTeamRespawnLivesRestored", 
    "onVehicleDeployed", 
    "playerLives", 
    "respawnInfo", 
    "respawnPlayer", 
    "restoredTeamRespawnLives", 
    "sendSwitchVehSetupsLayout", 
    "setViewComponents", 
    "showUiAllowed", 
    "spawnVehicle", 
    "startControl", 
    "stopControl", 
    "switchVehSetupsLayout", 
    "updatePlayerRespawnLives", 
    "updateRespawnCooldowns", 
    "updateRespawnInfo", 
    "updateRespawnVehicles", 
    "updateVehicleLimits", 
    "vehicles"
  ], 
  "bases": [
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__clearRespawnSoundNotificationCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__onRoundFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__setRespawnSoundNotificationCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__setShowUiAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__startTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__stopTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__triggerRespawnSoundNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__updateRespawnInfoExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.chooseVehicleForRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.isRespawnVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.movingToRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.playerLives

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.respawnInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.respawnPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.restoredTeamRespawnLives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.sendSwitchVehSetupsLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD, groupID, layoutIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.showUiAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.spawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.switchVehSetupsLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD, groupID, layoutIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.updatePlayerRespawnLives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnLives)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.updateRespawnCooldowns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cooldowns)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.updateRespawnInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.updateRespawnVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.updateVehicleLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_showSysMessage", 
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager._showSysMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager.getDefaultCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager.lookupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "hide", 
    "setBattleCtx", 
    "setLimits", 
    "setRespawnInfoExt", 
    "show", 
    "start", 
    "updateTimer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.setBattleCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.setLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.setRespawnInfoExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo, setupIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehs, isLimited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.updateTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Timers and Scheduling

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getInvalidProgressions", 
    "getSettings", 
    "isDisabledFor", 
    "isEnabled", 
    "isExistsFor", 
    "isSwitchSetupFeatureEnabled", 
    "processVehExtData"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.getInvalidProgressions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, existingIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.isDisabledFor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.isExistsFor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.processVehExtData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType, extData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### frontline.gui.battle_control.controllers.base_respawn_ctrl.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.REQUEST_COOLDOWN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 86, 
  "attribute_names": [
    "ABILITIES", 
    "ANONYMIZER", 
    "APPLY_ADDITIONAL_XP", 
    "BADGES", 
    "BLUEPRINTS_CONVERT_SALE", 
    "BPF_COMMAND", 
    "BPF_SEEN", 
    "BUY_BATTLE_PASS", 
    "BUY_BATTLE_PASS_LEVELS", 
    "CALL_GM_METHOD", 
    "CHANGE_EVENT_ENQUEUE_DATA", 
    "CLIENT_LOG_UX_DATA_COOLDOWN", 
    "CLIENT_LOG_XMPP_DATA_COOLDOWN", 
    "CMD_BUY_VEHICLE", 
    "CMD_CHALLENGES_CHEAT", 
    "CMD_CHALLENGE_ACTIVATE", 
    "CMD_CHALLENGE_RESTART", 
    "CMD_CHALLENGE_SURRENDER", 
    "CMD_EASY_TANK_EQUIP_APPLY", 
    "CMD_EQUIP_OPT_DEVS_SEQUENCE", 
    "CMD_EQUIP_TMAN", 
    "CMD_EXCHANGE", 
    "CMD_FREE_XP_CONV", 
    "CMD_PET_SYSTEM_ADD_SYNERGY", 
    "CMD_PET_SYSTEM_BUY_PET", 
    "CMD_PET_SYSTEM_INTERACT_WITH_EVENT", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET_BONUS", 
    "CMD_PET_SYSTEM_SELECT_PET_NAME", 
    "CMD_PET_SYSTEM_SELECT_PET_STATE_BEHAVIOR", 
    "CMD_REMOVE_ONBOARDING", 
    "CMD_SELLING", 
    "CMD_TMAN_RESTORE", 
    "COMPLEX_OPERATION", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "DISMOUNT_ENHANCEMENT", 
    "EQUIP_ENHANCEMENT", 
    "EQUIP_OPTDEV", 
    "FILL_ALL_TANKMEN_SKILLS", 
    "FLUSH_RELATIONS", 
    "FL_REWARD", 
    "GM_KEEP_ALIVE", 
    "LOOTBOX", 
    "LOOTBOX_REROLL", 
    "MAKE_DENUNCIATION", 
    "MAPS_TRAINING_INITIAL_CONFIGURATION", 
    "NATION_CHANGE", 
    "PAWN_FREE_AWARD_LIST", 
    "PLAYERS_GLOBAL_RATING", 
    "PLAYER_CLAN_INFO", 
    "PLAYER_DOSSIER", 
    "PLAYER_GLOBAL_RATING", 
    "POST_PROGRESSION_BASE", 
    "POST_PROGRESSION_CELL", 
    "PREBATTLE_CREATION", 
    "PREBATTLE_INVITES", 
    "PREBATTLE_JOIN", 
    "PREBATTLE_NOT_READY", 
    "PREBATTLE_TEAM_NOT_READY", 
    "PREFERRED_MAPS", 
    "RECEIVE_OFFER_GIFT", 
    "RECEIVE_OFFER_GIFT_MULTIPLE", 
    "REPAIR_VEHICLE", 
    "REQUEST_CHAT_TOKEN", 
    "REQUEST_TOKEN", 
    "REQUEST_WEB_TOKEN", 
    "RESET_ALL_TANKMEN_SKILLS", 
    "RUN_QUEST", 
    "SEND_INVITATION_COOLDOWN", 
    "SET_ACHIEVEMENTS20_LAYOUT", 
    "SET_OFFER_BANNER_SEEN", 
    "SET_VIVOX_PRESENCE", 
    "SINGLE_TOKEN", 
    "SYNC_GIFTS", 
    "TANKMAN_RESPECIALIZE", 
    "UNIT_BROWSER_REFRESH", 
    "UNIT_CHANGE_FLAGS", 
    "UNIT_SET_READY", 
    "UNIT_UPDATE_EXTRAS", 
    "UPDATE_IN_BATTLE_PLAYER_RELATIONS", 
    "VEHICLE_BAN_SELECTION", 
    "VEHICLE_IN_BATTLE_SWITCH", 
    "WATCH_REPLAY"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.ViewComponentsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_viewComponents", 
    "clearViewComponents", 
    "setViewComponents"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.ViewComponentsController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.ViewComponentsController"
}

**Additional Topics:** User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.ViewComponentsController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.ViewComponentsController"
}

**Additional Topics:** User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl._RESPAWN_SOUND_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

start_battle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_RespawnInfo(vehicleID, respawnTime, autoRespawnTime, respawnZones, chosenRespawnZone, vehSetupsIndexes)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "autoRespawnTime", 
    "chosenRespawnZone", 
    "respawnTime", 
    "respawnZones", 
    "vehSetupsIndexes", 
    "vehicleID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _RespawnInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _RespawnInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.autoRespawnTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.chosenRespawnZone

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.respawnTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.respawnZones

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Maps and Environment

### frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.vehSetupsIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.vehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl._SWITCH_SETUPS_ACTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_Vehicle(intCD, strCD, battleAbilities, crewDescrs, customRoleSlotTypeId, settings, vehPostProgression, vehSetups, vehSetupsIndexes, disabledSwitchGroupIDs)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "battleAbilities", 
    "crewDescrs", 
    "customRoleSlotTypeId", 
    "disabledSwitchGroupIDs", 
    "intCD", 
    "settings", 
    "strCD", 
    "vehPostProgression", 
    "vehSetups", 
    "vehSetupsIndexes"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _Vehicle object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _Vehicle object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.crewDescrs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.customRoleSlotTypeId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.disabledSwitchGroupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.strCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.vehPostProgression

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.vehSetups

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.vehSetupsIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.base_respawn_ctrl.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.base_respawn_ctrl.defaultdict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.g_playerEvents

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.getSoundNotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (avatar=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.base_respawn_ctrl.unpackVehSetupsIndexes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehSetupsIndexes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

## Relationships

- frontline.gui.battle_control.controllers.base_respawn_ctrl.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.defaultdict - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.defaultdict.copy (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.ViewComponentsController - **INHERITS** -> gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.ViewComponentsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.ViewComponentsController.setViewComponents (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.ViewComponentsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager - **INHERITS** -> gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager._showSysMessage (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BattleCooldownManager.lookupName (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **INHERITS** -> gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__setShowUiAllowed (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.respawnInfo (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.stopControl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.sendSwitchVehSetupsLayout (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__refresh (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__clearRespawnSoundNotificationCallback (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.movingToRespawn (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.getLimits (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__updateRespawnInfoExt (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.updateRespawnCooldowns (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.updateVehicleLimits (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__setRespawnSoundNotificationCallback (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.playerLives (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.spawnVehicle (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.restoredTeamRespawnLives (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.updateRespawnInfo (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.showUiAllowed (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.switchVehSetupsLayout (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__triggerRespawnSoundNotification (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__onRoundFinished (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.respawnPlayer (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.updateRespawnVehicles (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.getControllerID (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__startTimer (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__hide (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.updatePlayerRespawnLives (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.isRespawnVisible (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.setViewComponents (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.chooseVehicleForRespawn (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__stopTimer (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController._show (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.vehicles (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController.startControl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.crewDescrs (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.vehSetupsIndexes (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.vehPostProgression (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle._make (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle._replace (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.battleAbilities (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle._asdict (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.strCD (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.customRoleSlotTypeId (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.intCD (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.settings (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.vehSetups (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl._Vehicle.disabledSwitchGroupIDs (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.updateTimer (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.hide (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.show (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.setBattleCtx (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.start (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.setLimits (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView.setRespawnInfoExt (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.vehSetupsIndexes (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.vehicleID (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo._make (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo._replace (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo._asdict (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.respawnTime (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.respawnZones (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.autoRespawnTime (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl._RespawnInfo.chosenRespawnZone (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.isExistsFor (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.isDisabledFor (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.isEnabled (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.getSettings (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.getInvalidProgressions (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.processVehExtData (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled (Runtime class dictionary)
- frontline.gui.battle_control.controllers.base_respawn_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.base_respawn_ctrl - **IMPORTS** -> Event (Runtime module namespace reference)