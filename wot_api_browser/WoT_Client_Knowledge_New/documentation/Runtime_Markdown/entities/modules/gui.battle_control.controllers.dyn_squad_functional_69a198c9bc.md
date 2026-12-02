# gui.battle_control.controllers.dyn_squad_functional

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.dyn_squad_functional
- **Objects:** 139
- **Updated:** 2026-12-02 11:04:04

## Objects

### gui.battle_control.controllers.dyn_squad_functional

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/dyn_squad_functional.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ACTION_MESSAGE_TYPE", 
    "BATTLE_CTRL_ID", 
    "ClientActionMessage", 
    "CommandMapping", 
    "DYN_SQUAD_TYPE", 
    "DynSquadArenaController", 
    "DynSquadFunctional", 
    "DynSquadMessagesController", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "FULL_SQUAD_MEMBERS_COUNT", 
    "IAnonymizerController", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "IS_CHINA", 
    "Keys", 
    "LOG_DEBUG", 
    "R", 
    "SQUAD_MEMBERS_COUNT", 
    "SoundEffectsId", 
    "TYPE_CHECKING", 
    "USER_TAG", 
    "VOIP", 
    "_DYN_SQUAD_ASSISTANCE_BEEN_REQUESTED", 
    "_DYN_SQUAD_BEEN_EXCLUDED_PLATOON", 
    "_DYN_SQUAD_LEFT_PLATOON", 
    "_DYN_SQUAD_PLATOON_CREATED", 
    "_DYN_SQUAD_PLATOON_DISMISSED", 
    "_DYN_SQUAD_PLATOON_JOINED", 
    "_DYN_SQUAD_PLAYER_JOINED_PLATOON", 
    "_DynSquadActionMessage", 
    "_DynSquadSoundsController", 
    "_R_DYN_SQUAD", 
    "_getVIOPState", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "g_messengerEvents", 
    "getKey", 
    "getReadableKey", 
    "prbInvitesProperty", 
    "sf_battle", 
    "viewitems"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.ACTION_MESSAGE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMMENDATIONS", 
    "DYN_SQUAD", 
    "ERROR", 
    "FAIRPLAY_WARNING", 
    "PLAYER", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getMessage", 
    "getType", 
    "setMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatMessage"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage.setMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DYN_SQUAD_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALLY", 
    "ENEMY", 
    "OWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_DynSquadArenaController__handleBattleLoading", 
    "_DynSquadArenaController__handleModifiedInvitesList", 
    "_DynSquadArenaController__onReceivedInviteModified", 
    "_DynSquadArenaController__onSentInviteListModified", 
    "_iAmJoinedSquad", 
    "_inviteReceived", 
    "_inviteSent", 
    "_someoneJoinedAlliedSquad", 
    "_someoneJoinedEnemySquad", 
    "_someoneJoinedMySquad", 
    "_squadCreatedByAllies", 
    "_squadCreatedByEnemies", 
    "_squadCreatedImOwner", 
    "_squadCreatedImRecruit", 
    "destroy", 
    "prbInvites", 
    "process"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._DynSquadArenaController__handleBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._DynSquadArenaController__handleModifiedInvitesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, added, changed, deleted, inviteDataReceiver, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._DynSquadArenaController__onReceivedInviteModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, added, changed, deleted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._DynSquadArenaController__onSentInviteListModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, added, changed, deleted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._iAmJoinedSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, squadNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._inviteReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._inviteSent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._someoneJoinedAlliedSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, squadNum, receiver)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._someoneJoinedEnemySquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, squadNum, receiver)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._someoneJoinedMySquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, squadNum, receiver)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._squadCreatedByAllies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, squadNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._squadCreatedByEnemies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, squadNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._squadCreatedImOwner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, squadNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._squadCreatedImRecruit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, squadNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController.prbInvites

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController.process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerVehVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynSquadFunctional__checkIfAccountCreatedOrJoinedDynSquad", 
    "_DynSquadFunctional__eManager", 
    "_DynSquadFunctional__msgsCtrl", 
    "_DynSquadFunctional__soundCtrl", 
    "_DynSquadFunctional__wasOwnSquadCreated", 
    "getControllerID", 
    "onDynSquadCreatedOrJoined", 
    "stopControl", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional._DynSquadFunctional__checkIfAccountCreatedOrJoinedDynSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerVehVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynSquadMessagesController__getState", 
    "_DynSquadMessagesController__sendMessage", 
    "_iAmJoinedSquad", 
    "_inviteReceived", 
    "_inviteSent", 
    "_someoneJoinedAlliedSquad", 
    "_someoneJoinedMySquad", 
    "_squadCreatedByAllies", 
    "_squadCreatedByEnemies", 
    "_squadCreatedImOwner", 
    "_squadCreatedImRecruit"
  ], 
  "bases": [
    "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._DynSquadMessagesController__getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._DynSquadMessagesController__sendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._iAmJoinedSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, squadNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._inviteReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._inviteSent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._someoneJoinedAlliedSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, squadNum, receiver)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._someoneJoinedMySquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, squadNum, receiver)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._squadCreatedByAllies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, squadNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._squadCreatedByEnemies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, squadNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._squadCreatedImOwner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, squadNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._squadCreatedImRecruit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, squadNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.EVENT_BUS_SCOPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.dyn_squad_functional.FULL_SQUAD_MEMBERS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isAnonymized", 
    "isEnabled", 
    "isInBattle", 
    "isRestricted", 
    "onStateChanged", 
    "setAnonymized"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController.isAnonymized

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController.isRestricted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController.setAnonymized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.updatePriorityChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, chatCommand, durationMS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.updateTriggeredChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatCommands, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider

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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.IS_CHINA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.dyn_squad_functional.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.SQUAD_MEMBERS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.SoundEffectsId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACTIVATE_ADDITIONAL_BRIEFING", 
    "ACTIVATE_BATTLE_PAYMENTS", 
    "ACTIVATE_DEFENCE_PERIOD", 
    "ACTIVATE_EVACUATION", 
    "ACTIVATE_HEAVY_TRUCKS", 
    "ACTIVATE_MILITARY_MANEUVERS", 
    "ACTIVATE_REQUISITION", 
    "ACTIVATE_SPECIALMISSION", 
    "ACTIVATE_TACTICAL_TRAINING", 
    "BATTLE_ROOM_TIMER_ALERT", 
    "CS_ANIMATION_DIVISION_DOWN", 
    "CS_ANIMATION_DIVISION_UP", 
    "CS_ANIMATION_DIVISION_UP_ALT", 
    "CS_ANIMATION_LEAGUE_DOWN", 
    "CS_ANIMATION_LEAGUE_UP", 
    "DEACTIVATE_DEFENCE_PERIOD", 
    "DYN_SQUAD_STARTING_DYNAMIC_PLATOON", 
    "EARN_CREDITS", 
    "EARN_CREDITS_GOLD", 
    "EARN_CRYSTAL", 
    "EARN_DEFAULT_SOUND", 
    "EARN_EQUIP_COIN", 
    "EARN_EVENT_COIN", 
    "EARN_GOLD", 
    "END_BUILDING_PROCESS_POSTFIX", 
    "ENEMY_DIRECTION_HOVER", 
    "ENEMY_DIRECTION_SELECTED", 
    "FORT_CLAN_WAR_DECLARED", 
    "MY_DIRECTION_SELECTED", 
    "RUDY_DOG", 
    "SELECT_RADIAL_BUTTON", 
    "SPEND_CREDITS", 
    "SPEND_CREDITS_GOLD", 
    "SPEND_CRYSTAL", 
    "SPEND_DEFAULT_SOUND", 
    "SPEND_EVENT_COIN", 
    "SPEND_GOLD", 
    "TRANSPORT_APPROVE", 
    "TRANSPORT_ENTER", 
    "TRANSPORT_EXIT", 
    "TRANSPORT_FIRST_STEP", 
    "TRANSPORT_NEXT_STEP", 
    "_FORT_CLAN_WAR_RESULT_PREFIX", 
    "getEndBuildingProcess", 
    "getFortClanWarResult"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Visual Effects, Equipment and Consumables

### gui.battle_control.controllers.dyn_squad_functional.SoundEffectsId.getEndBuildingProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, buildingID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.SoundEffectsId"
}

**Additional Topics:** Sound and Audio, Battle Logic, Visual Effects, Equipment and Consumables

### gui.battle_control.controllers.dyn_squad_functional.SoundEffectsId.getFortClanWarResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResult)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.SoundEffectsId"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Visual Effects

### gui.battle_control.controllers.dyn_squad_functional.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.USER_TAG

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.USER_TAG"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.dyn_squad_functional.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.USER_TAG"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.dyn_squad_functional.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.USER_TAG"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.USER_TAG"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional._DYN_SQUAD_ASSISTANCE_BEEN_REQUESTED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dyn_squad_assistance_been_requested

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional._DYN_SQUAD_BEEN_EXCLUDED_PLATOON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dyn_squad_been_excluded_platoon

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional._DYN_SQUAD_LEFT_PLATOON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dyn_squad_left_platoon

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional._DYN_SQUAD_PLATOON_CREATED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dyn_squad_platoon_created

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional._DYN_SQUAD_PLATOON_DISMISSED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dyn_squad_platoon_dismissed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional._DYN_SQUAD_PLATOON_JOINED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dyn_squad_platoon_joined

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional._DYN_SQUAD_PLAYER_JOINED_PLATOON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dyn_squad_player_joined_platoon

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional._DynSquadActionMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "squadNum", 
    "squadType"
  ], 
  "bases": [
    "messenger.proto.shared_messages.ClientActionMessage"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional._DynSquadActionMessage.squadNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional._DynSquadActionMessage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional._DynSquadActionMessage.squadType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional._DynSquadActionMessage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_DynSquadSoundsController__playSound", 
    "_iAmJoinedSquad", 
    "_inviteReceived", 
    "_someoneJoinedMySquad", 
    "_squadCreatedImOwner", 
    "_squadCreatedImRecruit", 
    "app"
  ], 
  "bases": [
    "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._DynSquadSoundsController__playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._iAmJoinedSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, squadNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._inviteReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._someoneJoinedMySquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, squadNum, receiver)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._squadCreatedImOwner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, squadNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._squadCreatedImRecruit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, squadNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional._R_DYN_SQUAD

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional._getVIOPState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.getKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.getReadableKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.prbInvitesProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.dyn_squad_functional.sf_battle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.dyn_squad_functional.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

## Relationships

- gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage - **INHERITS** -> messenger.proto.interfaces.IChatMessage (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage.getMessage (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage.setMessage (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage.getType (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.sf_battle - **INHERITS** -> gui.app_loader.decorators.app_getter (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.battle_control.controllers.dyn_squad_functional.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.USER_TAG - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.USER_TAG - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.USER_TAG - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.USER_TAG.filterSharedTags (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.USER_TAG - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.dyn_squad_functional - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController - **INHERITS** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._DynSquadSoundsController__playSound (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._squadCreatedImOwner (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController.app (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._squadCreatedImRecruit (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._inviteReceived (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._someoneJoinedMySquad (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._iAmJoinedSquad (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController.isAnonymized (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController.isRestricted (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController.isEnabled (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController.isInBattle (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController.setAnonymized (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional - **IMPORTS** -> VOIP (Runtime module namespace reference)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.ACTION_MESSAGE_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._DynSquadArenaController__onReceivedInviteModified (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._squadCreatedImOwner (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._iAmJoinedSquad (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._DynSquadArenaController__handleModifiedInvitesList (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController.destroy (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._someoneJoinedMySquad (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._squadCreatedByAllies (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._DynSquadArenaController__onSentInviteListModified (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController.prbInvites (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._squadCreatedImRecruit (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._inviteReceived (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._someoneJoinedEnemySquad (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController.process (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._DynSquadArenaController__handleBattleLoading (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._squadCreatedByEnemies (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._inviteSent (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._someoneJoinedAlliedSquad (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DYN_SQUAD_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional._DynSquadFunctional__checkIfAccountCreatedOrJoinedDynSquad (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional.updateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController - **INHERITS** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._squadCreatedImOwner (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._iAmJoinedSquad (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._someoneJoinedMySquad (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._squadCreatedImRecruit (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._inviteReceived (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._squadCreatedByEnemies (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._inviteSent (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._squadCreatedByAllies (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._DynSquadMessagesController__sendMessage (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._DynSquadMessagesController__getState (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._someoneJoinedAlliedSquad (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- gui.battle_control.controllers.dyn_squad_functional.prbInvitesProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional - **IMPORTS** -> Keys (Runtime module namespace reference)
- gui.battle_control.controllers.dyn_squad_functional._DynSquadActionMessage - **INHERITS** -> messenger.proto.shared_messages.ClientActionMessage (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional._DynSquadActionMessage - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dyn_squad_functional._DynSquadActionMessage.squadNum (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional._DynSquadActionMessage - **DECLARES_PROPERTY** -> gui.battle_control.controllers.dyn_squad_functional._DynSquadActionMessage.squadType (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.battle_control.controllers.dyn_squad_functional.SoundEffectsId - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.SoundEffectsId - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.SoundEffectsId.getEndBuildingProcess (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.SoundEffectsId - **DECLARES_METHOD** -> gui.battle_control.controllers.dyn_squad_functional.SoundEffectsId.getFortClanWarResult (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional - **IMPORTS** -> Event (Runtime module namespace reference)