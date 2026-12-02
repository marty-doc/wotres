# gui.battle_control.controllers.anonymizer_fakes_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.anonymizer_fakes_ctrl
- **Objects:** 116
- **Updated:** 2026-12-02 11:03:58

## Objects

### gui.battle_control.controllers.anonymizer_fakes_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "AnonymizerFakesController", 
    "BATTLE_CTRL_ID", 
    "BattleCooldownManager", 
    "BattleUserActions", 
    "BattleUserEntity", 
    "BigWorld", 
    "CLIENT_ACTION_ID", 
    "ChatCoolDownError", 
    "CurrentBattleUserEntity", 
    "IAnonymizerFakesController", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "RelationsCacheRecord", 
    "USER_ACTION_ID", 
    "USER_TAG", 
    "UserEntityScope", 
    "UsersStorage", 
    "_ACTION_BY_TAG", 
    "_CREATION_UPDATED_TAGS", 
    "_IGNORED_DEPS_TAGS", 
    "_IGNORE_TMP_DEPS_TAGS", 
    "_RelationData", 
    "_logger", 
    "absolute_import", 
    "constants", 
    "g_messengerEvents", 
    "getAvatarSessionID", 
    "logging", 
    "proto_getter", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_AnonymizerFakesController__addBattleFriend", 
    "_AnonymizerFakesController__addBattleIgnored", 
    "_AnonymizerFakesController__addBattleUser", 
    "_AnonymizerFakesController__arenaDP", 
    "_AnonymizerFakesController__avatarSessionID", 
    "_AnonymizerFakesController__buildBattleUser", 
    "_AnonymizerFakesController__clear", 
    "_AnonymizerFakesController__cooldown", 
    "_AnonymizerFakesController__fakeIDs", 
    "_AnonymizerFakesController__getAccDBID", 
    "_AnonymizerFakesController__isCooldown", 
    "_AnonymizerFakesController__mergeRelations", 
    "_AnonymizerFakesController__mergedDBIDs", 
    "_AnonymizerFakesController__modifyRelations", 
    "_AnonymizerFakesController__notifyModification", 
    "_AnonymizerFakesController__postProcs", 
    "_AnonymizerFakesController__relationsCache", 
    "_AnonymizerFakesController__removeBattleIgnored", 
    "addBattleFriend", 
    "addBattleIgnored", 
    "addTmpIgnored", 
    "addVehicleInfo", 
    "getControllerID", 
    "invalidateVehiclesInfo", 
    "mute", 
    "proto", 
    "removeBattleFriend", 
    "removeBattleIgnored", 
    "removeTmpIgnored", 
    "stopControl", 
    "unmute", 
    "updateVehiclesInfo", 
    "usersStorage"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IAnonymizerFakesController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__addBattleFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__addBattleIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__addBattleUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__buildBattleUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__getAccDBID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__isCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__mergeRelations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__modifyRelations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__notifyModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__removeBattleIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.addBattleFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.addBattleIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.addTmpIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.mute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.removeBattleFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.removeBattleIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.removeTmpIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.unmute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.anonymizer_fakes_ctrl.BATTLE_CTRL_ID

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleCooldownManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleCooldownManager.getDefaultCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleCooldownManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleCooldownManager.lookupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleCooldownManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ADD_FRIEND", 
    "ADD_IGNORED", 
    "REMOVE_FRIEND", 
    "REMOVE_IGNORED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getScope", 
    "_sessionProvider", 
    "getFullName", 
    "setSharedProps"
  ], 
  "bases": [
    "messenger.proto.entities.UserEntity"
  ]
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity._getScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity.getFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity.setSharedProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.CLIENT_ACTION_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ADD_FRIEND", 
    "ADD_GROUP", 
    "ADD_IGNORED", 
    "APPROVE_FRIENDSHIP", 
    "CANCEL_FRIENDSHIP", 
    "CHANGE_GROUP", 
    "CREATE_USER_ROOM", 
    "FIND_USERS_BY_PREFIX", 
    "JOIN_CLAN_ROOM", 
    "JOIN_USER_ROOM", 
    "LEAVE_USER_ROOM", 
    "REMOVE_FRIEND", 
    "REMOVE_IGNORED", 
    "REMOVE_NOTE", 
    "RQ_FRIENDSHIP", 
    "RQ_HISTORY", 
    "SEARCH_USER_ROOM", 
    "SEND_MESSAGE", 
    "SET_MUTE", 
    "SET_NOTE", 
    "UNSET_MUTE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.ChatCoolDownError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getMessage"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientActionError"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.anonymizer_fakes_ctrl.ChatCoolDownError.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.ChatCoolDownError"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getGuiType", 
    "getTags", 
    "isCurrentPlayer"
  ], 
  "bases": [
    "messenger.proto.entities.BattleUserEntity"
  ]
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity.getGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity.isCurrentPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "addBattleFriend", 
    "addBattleIgnored", 
    "addTmpIgnored", 
    "getCtrlScope", 
    "mute", 
    "removeBattleFriend", 
    "removeBattleIgnored", 
    "removeTmpIgnored", 
    "unmute"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.addBattleFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.addBattleIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.addTmpIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.mute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.removeBattleFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.removeBattleIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.removeTmpIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.unmute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.MessengerStorageDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### gui.battle_control.controllers.anonymizer_fakes_ctrl.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.MessengerStorageDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### gui.battle_control.controllers.anonymizer_fakes_ctrl.PROTO_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_RelationsCacheRecord__addRelation", 
    "_RelationsCacheRecord__checkRelation", 
    "_RelationsCacheRecord__removeRelation", 
    "addFriend", 
    "addIgnored", 
    "addTmpIgnored", 
    "clear", 
    "getRecordID", 
    "isFriend", 
    "isIgnored", 
    "isTmpIgnored", 
    "pack", 
    "removeFriend", 
    "removeIgnored", 
    "removeTmpIgnored", 
    "unpack"
  ], 
  "bases": [
    "gui.battle_control.battle_cache.cache_records.AbstractCacheRecord"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord._RelationsCacheRecord__addRelation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, relationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord._RelationsCacheRecord__checkRelation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, relationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord._RelationsCacheRecord__removeRelation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, relationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.addFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.addIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.addTmpIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.getRecordID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.isFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.isIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.isTmpIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.removeFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.removeIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.removeTmpIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_ACTION_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "FRIEND_ADDED", 
    "FRIEND_REMOVED", 
    "GROUPS_CHANGED", 
    "IGNORED_ADDED", 
    "IGNORED_REMOVED", 
    "MUTE_SET", 
    "MUTE_UNSET", 
    "NOTE_CHANGED", 
    "SUBSCRIPTION_CHANGED", 
    "TMP_IGNORED_ADDED", 
    "TMP_IGNORED_REMOVED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UserEntityScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl._RelationData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "databaseID", 
    "isValid", 
    "name", 
    "sessionID", 
    "vehicleID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl._RelationData.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl._RelationData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl._logger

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.anonymizer_fakes_ctrl.getAvatarSessionID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.proto_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.anonymizer_fakes_ctrl.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.proto_getter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord - **INHERITS** -> gui.battle_control.battle_cache.cache_records.AbstractCacheRecord (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.isIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.removeTmpIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.removeFriend (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.addTmpIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord._RelationsCacheRecord__removeRelation (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord._RelationsCacheRecord__checkRelation (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.unpack (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.removeIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.addFriend (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.isFriend (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.clear (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.addIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.getRecordID (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord._RelationsCacheRecord__addRelation (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.isTmpIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.pack (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleCooldownManager - **INHERITS** -> gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleCooldownManager - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleCooldownManager - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleCooldownManager.lookupName (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity - **INHERITS** -> messenger.proto.entities.BattleUserEntity (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity.getTags (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity.getGuiType (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity.isCurrentPlayer (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.ChatCoolDownError - **INHERITS** -> messenger.proto.shared_errors.ClientActionError (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.ChatCoolDownError - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.ChatCoolDownError.getMessage (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserActions - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG.filterSharedTags (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UserEntityScope - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.MessengerStorageDescriptor - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.CLIENT_ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getGroups (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getEmptyGroups (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.reduce (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.all (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getGroupsDict (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getUser (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.removeUser (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.isGroupEmpty (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getCount (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage._getServerRevKey (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.removeTags (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.markAsBreaker (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getOpenedGroups (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.setOpenedGroups (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.setUser (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.setClanMembersList (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.clearBreakers (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.isClanMember (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getUserGuiType (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage._getCachedData (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage._setCachedData (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.addUser (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.clear (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getList (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.switch (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.isGroupExists (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.addEmptyGroup (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IAnonymizerFakesController (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__addBattleUser (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__modifyRelations (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.removeTmpIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__getAccDBID (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__clear (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.addBattleIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__isCooldown (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__mergeRelations (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.addTmpIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.removeBattleFriend (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__buildBattleUser (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__notifyModification (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.unmute (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__removeBattleIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.mute (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__addBattleIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.removeBattleIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.updateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__addBattleFriend (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.addBattleFriend (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.removeTmpIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.mute (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.unmute (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.addBattleIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.addTmpIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.removeBattleIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.removeBattleFriend (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.addBattleFriend (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl._RelationData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl._RelationData - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl._RelationData.isValid (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity - **INHERITS** -> messenger.proto.entities.UserEntity (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity.getFullName (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity._getScope (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity.setSharedProps (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.proto_getter - **DECLARES_METHOD** -> gui.battle_control.controllers.anonymizer_fakes_ctrl.proto_getter.get (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)