# gui.battle_control.controllers.msgs_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.msgs_ctrl
- **Objects:** 100
- **Updated:** 2026-12-02 11:04:08

## Objects

### gui.battle_control.controllers.msgs_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/msgs_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattleMessagesController", 
    "BattleMessagesPlayer", 
    "BattleReplay", 
    "BattleRoyaleBattleMessagesController", 
    "BattleRoyaleBattleMessagesPlayer", 
    "BigWorld", 
    "EPIC_BATTLE_KEYS", 
    "EpicBattleMessagesController", 
    "EpicBattleMessagesPlayer", 
    "Event", 
    "IBattleController", 
    "IBattleSessionProvider", 
    "_ALLY_KILLED_SOUND", 
    "_AR_INDICES", 
    "_ATTACK_REASON_CODE", 
    "_BRBattleMessagesMixin", 
    "_ENEMY_KILLED_SOUND", 
    "_ENTITY_TYPE", 
    "_PLAYER_KILL_ALLY_SOUND", 
    "_PLAYER_KILL_ENEMY_SOUND", 
    "_getSpawnedBotMsgData", 
    "_isHideVehicleKilledMsg", 
    "absolute_import", 
    "createBattleMessagesCtrl", 
    "dependency", 
    "g_replayEvents", 
    "isHunterBot", 
    "isSpawnedBot", 
    "weakref"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_BattleMessagesController__getDamageInfo", 
    "_BattleMessagesController__getEntityString", 
    "_BattleMessagesController__getEntityStringDeathZone", 
    "_BattleMessagesController__getKillInfo", 
    "_BattleMessagesController__initSpecEntityStringFuncsByCode", 
    "_BattleMessagesController__specEntityStringByCode", 
    "_arenaDP", 
    "_arenaVisitor", 
    "_attackReasonCodes", 
    "_battleCtx", 
    "_buffer", 
    "_eManager", 
    "_getAttackReasonCodes", 
    "_getEntityType", 
    "_isUIPopulated", 
    "getControllerID", 
    "onShowDestructibleEntityMessageByCode", 
    "onShowPlayerMessageByCode", 
    "onShowPlayerMessageByKey", 
    "onShowVehicleErrorByKey", 
    "onShowVehicleMessageByCode", 
    "onShowVehicleMessageByKey", 
    "onUIPopulated", 
    "showAllyHitMessage", 
    "showDestructibleEntityDestroyedMessage", 
    "showVehicleDamageInfo", 
    "showVehicleError", 
    "showVehicleKilledMessage", 
    "showVehicleMessage", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._BattleMessagesController__getDamageInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, code, entityID, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._BattleMessagesController__getEntityString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, entityID, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._BattleMessagesController__getEntityStringDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, entityID, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._BattleMessagesController__getKillInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, targetID, attackerID, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._BattleMessagesController__initSpecEntityStringFuncsByCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._getAttackReasonCodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.onUIPopulated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showAllyHitMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showDestructibleEntityDestroyedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, destructibleID, attackerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showVehicleDamageInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showVehicleError

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showVehicleKilledMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, targetID, attackerID, equipmentID, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showVehicleMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattleMessagesPlayer__onWatcherNotify", 
    "showAllyHitMessage", 
    "showDestructibleEntityDestroyedMessage", 
    "showInfoMessage", 
    "showVehicleDamageInfo", 
    "showVehicleError", 
    "showVehicleKilledMessage", 
    "showVehicleMessage", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer._BattleMessagesPlayer__onWatcherNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showAllyHitMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showDestructibleEntityDestroyedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, destructibleID, attackerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showInfoMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showVehicleDamageInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showVehicleError

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showVehicleKilledMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, targetID, attackerID, equipmentID, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showVehicleMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "showAllyHitMessage", 
    "showVehicleKilledMessage"
  ], 
  "bases": [
    "gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin", 
    "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesController.showAllyHitMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesController.showVehicleKilledMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, targetID, attackerID, equipmentID, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "showAllyHitMessage", 
    "showVehicleKilledMessage"
  ], 
  "bases": [
    "gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin", 
    "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesPlayer.showAllyHitMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesPlayer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesPlayer.showVehicleKilledMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, targetID, attackerID, equipmentID, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesPlayer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.msgs_ctrl.EPIC_BATTLE_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HAS_RESPAWNS", 
    "PHYSICAL_SECTOR", 
    "PLAYER_GROUP", 
    "RANK", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.EPIC_BATTLE_KEYS.getKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.EPIC_BATTLE_KEYS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.EPIC_BATTLE_KEYS.getSortingKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.EPIC_BATTLE_KEYS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_messageIsAllowedInEpicBattle", 
    "showVehicleKilledMessage"
  ], 
  "bases": [
    "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesController._messageIsAllowedInEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, attackerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesController.showVehicleKilledMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, targetID, attackerID, equipmentID, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_messageIsAllowedInEpicBattle", 
    "showVehicleKilledMessage"
  ], 
  "bases": [
    "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesPlayer._messageIsAllowedInEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, attackerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesPlayer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesPlayer.showVehicleKilledMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, targetID, attackerID, equipmentID, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesPlayer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.msgs_ctrl.IBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider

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

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl._ALLY_KILLED_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ally_killed_by_enemy

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_battleCtx", 
    "_getEntityType", 
    "_playerChangedTeam"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin._getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin._playerChangedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl._ENEMY_KILLED_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

enemy_killed_by_ally

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl._ENTITY_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALLY", 
    "ENEMY", 
    "SELF", 
    "SUICIDE", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl._PLAYER_KILL_ALLY_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ally_killed_by_player

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl._PLAYER_KILL_ENEMY_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

enemy_killed_by_player

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl._getSpawnedBotMsgData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl._isHideVehicleKilledMsg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.msgs_ctrl.createBattleMessagesCtrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.g_replayEvents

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.msgs_ctrl.isHunterBot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleTags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.msgs_ctrl.isSpawnedBot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleTags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.msgs_ctrl.EPIC_BATTLE_KEYS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl.EPIC_BATTLE_KEYS - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.EPIC_BATTLE_KEYS.getSortingKeys (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.EPIC_BATTLE_KEYS - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.EPIC_BATTLE_KEYS.getKeys (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer - **INHERITS** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesController (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showVehicleDamageInfo (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer._BattleMessagesPlayer__onWatcherNotify (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showInfoMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showAllyHitMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showDestructibleEntityDestroyedMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showVehicleError (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showVehicleKilledMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.startControl (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showVehicleMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesController - **INHERITS** -> gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesController - **INHERITS** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesController (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesController.showVehicleKilledMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesController.showAllyHitMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showVehicleKilledMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showAllyHitMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._BattleMessagesController__getEntityString (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.onUIPopulated (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._BattleMessagesController__getKillInfo (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showVehicleMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._BattleMessagesController__getDamageInfo (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._BattleMessagesController__getEntityStringDeathZone (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showVehicleDamageInfo (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._getEntityType (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showDestructibleEntityDestroyedMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showVehicleError (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._getAttackReasonCodes (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._BattleMessagesController__initSpecEntityStringFuncsByCode (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesPlayer - **INHERITS** -> gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesPlayer - **INHERITS** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesPlayer.showVehicleKilledMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesPlayer.showAllyHitMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin._getEntityType (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin._playerChangedTeam (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesController - **INHERITS** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesController (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesController.showVehicleKilledMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesController._messageIsAllowedInEpicBattle (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl._ENTITY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> ReplayEvents._ReplayEvents (Instance found in module global namespace)
- gui.battle_control.controllers.msgs_ctrl - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.battle_control.controllers.msgs_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.msgs_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesPlayer - **INHERITS** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesPlayer.showVehicleKilledMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesPlayer._messageIsAllowedInEpicBattle (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl - **IMPORTS** -> Event (Runtime module namespace reference)